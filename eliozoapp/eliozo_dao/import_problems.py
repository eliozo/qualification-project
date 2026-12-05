"""Import olympiad problems from external Git problem repositories.

The problem directories to publish are listed in ONE place,
``worksheet-generation-with-llms/scripts/setup/rdf_problems.yaml`` (expanded by
``problem_collections.py`` next to it; ``problems_to_turtle.py`` reads the same
file). For every listed, published directory the importer

  1. resolves a working copy of its repository: the sibling checkout named like
     the repository (``kapsitis/math`` -> ``<workspace>/math``, next to
     ``worksheet-generation-with-llms``) when it exists, otherwise a shallow,
     sparse clone kept under ``eliozoapp/data/problem_repos/<owner>-<repo>``;
  2. takes ``<dir>/content_<master>.md`` (with its metadata) and the
     ``content_<lang>.md`` of every ``markdown`` language (texts only);
  3. converts each file to ``<dir>-content_<lang>.ttl`` in the output directory
     using the converter from the ``worksheet-generation-with-llms`` checkout,
     and rejects files that are missing or yield no problems;
  4. copies the images next to those files (top level of each directory only,
     so OCR intermediates in ``work/`` are skipped) into one flat directory,
     which Flask serves as ``/static/eliozo/images/`` when ``USE_REMOTE_STATIC``
     is off, and Nginx on the server (``--images-dir /var/www/html/eliozo/images``).

Usage:
    python -m eliozo_dao.import_problems [--source auto|local|git]
                                         [--images-dir DIR | --no-images]
                                         [--images-only]

Afterwards rebuild the store with ``python -m eliozo_dao.load_rdf``.

Environment overrides: ``ELIOZO_PROBLEM_CONFIG`` (the YAML file),
``ELIOZO_IMAGES_DIR`` (image destination), ``WORKSHEET_GENERATION_ROOT``
(checkout that provides rdf_problems.yaml and the Markdown-to-Turtle converter).
"""

from __future__ import annotations

import argparse
import filecmp
import os
import re
import shutil
import stat
import subprocess
import sys
from dataclasses import dataclass, field
from glob import glob

_APP_ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))

PROBLEM_TTL_DIR = os.path.join(_APP_ROOT, "data", "problem_ttl")
REPO_CACHE_DIR = os.path.join(_APP_ROOT, "data", "problem_repos")
DEFAULT_IMAGES_DIR = os.path.join(_APP_ROOT, "eliozo", "static", "eliozo", "images")
DEFAULT_WORKSHEET_ROOT = os.path.normpath(
    os.path.join(_APP_ROOT, "..", "..", "worksheet-generation-with-llms"))
CONFIG_REL_PATH = os.path.join("scripts", "setup", "rdf_problems.yaml")

IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".gif", ".svg")
IMAGE_REF_RE = re.compile(r"!\[[^\]]*\]\(([^()\s/\\]+\.(?:png|jpe?g|gif|svg))\)", re.IGNORECASE)

RDF_TYPE = "http://www.w3.org/1999/02/22-rdf-syntax-ns#type"
ELIOZO_PROBLEM = "http://www.dudajevagatve.lv/eliozo#Problem"


@dataclass
class RepoConfig:
    name: str                       # cache directory name, e.g. kapsitis-math
    git_url: str | None
    branch: str
    local_checkout: str | None
    dirs: list = field(default_factory=list)   # problem_collections.ProblemDir, published only

    @property
    def sparse_paths(self):
        return sorted({d.path for d in self.dirs})


@dataclass(frozen=True)
class ContentFile:
    olympiad: str
    event: str
    lang: str
    is_master: bool
    path: str

    @property
    def ttl_name(self):
        return f"{self.event}-content_{self.lang}.ttl"


@dataclass
class Discovery:
    content_files: list[ContentFile] = field(default_factory=list)
    images: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)


def default_config_path(worksheet_root):
    return os.environ.get("ELIOZO_PROBLEM_CONFIG") or os.path.join(worksheet_root, CONFIG_REL_PATH)


def load_problem_collections(worksheet_root):
    """Import ``problem_collections`` (the rdf_problems.yaml reader) from the checkout."""
    setup_dir = os.path.join(worksheet_root, "scripts", "setup")
    if not os.path.isfile(os.path.join(setup_dir, "problem_collections.py")):
        raise RuntimeError(
            f"problem_collections.py not found under {setup_dir}. Check out "
            "worksheet-generation-with-llms next to qualification-project or set "
            "WORKSHEET_GENERATION_ROOT.")
    if setup_dir not in sys.path:
        sys.path.insert(0, setup_dir)
    import problem_collections
    return problem_collections


def load_config(path, worksheet_root=DEFAULT_WORKSHEET_ROOT):
    """rdf_problems.yaml -> one RepoConfig per (repository, branch), published dirs only.

    The local checkout of ``https://github.com/<owner>/<repo>`` is the sibling
    directory ``<repo>`` of the worksheet-generation-with-llms checkout.
    """
    if not os.path.isfile(path):
        raise ValueError(f"problem configuration not found: {path}")
    pc = load_problem_collections(worksheet_root)
    workspace = os.path.dirname(os.path.abspath(worksheet_root))
    repos = {}
    for d in pc.load_problem_dirs(path, published_only=True):
        if not d.repo:
            raise ValueError(f"{path}: collection {d.collection} has no repo")
        key = (d.repo, d.branch)
        if key not in repos:
            parts = d.repo.rstrip("/").split("/")
            name = "-".join(parts[-2:]) if len(parts) >= 2 else parts[-1]
            if d.branch not in ("master", "main"):
                name += "-" + re.sub(r"[^A-Za-z0-9._-]", "_", d.branch)
            repos[key] = RepoConfig(name=name, git_url=d.repo + ".git", branch=d.branch,
                                    local_checkout=os.path.join(workspace, parts[-1]))
        repos[key].dirs.append(d)
    if not repos:
        raise ValueError(f"{path}: no published problem directories")
    return list(repos.values())


# --------------------------------------------------------------------------- #
#  Working copies
# --------------------------------------------------------------------------- #

def resolve_checkout(repo, source, cache_dir=REPO_CACHE_DIR):
    """Return the directory holding the repository's files."""
    local = repo.local_checkout
    if source != "git" and local and os.path.isdir(local):
        print(f"[{repo.name}] using local checkout {local} (uncommitted edits included)")
        return local
    if source == "local":
        raise RuntimeError(f"[{repo.name}] local checkout not found: {local}")
    if not repo.git_url:
        raise RuntimeError(f"[{repo.name}] local checkout {local} not found and no git_url to clone")
    return sync_git_checkout(repo, os.path.join(cache_dir, repo.name))


def _git(*args):
    print("  $ git " + " ".join(args))
    subprocess.run(["git", *args], check=True)


def _rmtree(path):
    # Git marks pack files read-only, which makes a plain rmtree fail on Windows.
    def make_writable_and_retry(func, p, _exc):
        os.chmod(p, stat.S_IWRITE)
        func(p)

    if sys.version_info >= (3, 12):
        shutil.rmtree(path, onexc=make_writable_and_retry)
    else:
        shutil.rmtree(path, onerror=make_writable_and_retry)


def sync_git_checkout(repo, target):
    """Clone or update a shallow, sparse, blob-less copy of the olympiad dirs.

    A problem repository can be much larger than its olympiad directories
    (kapsitis/math is ~550 MB at HEAD, its problembase ~100 MB), so only the
    configured paths are ever downloaded. Needs git >= 2.27.
    """
    sparse_paths = repo.sparse_paths
    if os.path.isdir(os.path.join(target, ".git")):
        origin = subprocess.run(["git", "-C", target, "remote", "get-url", "origin"],
                                capture_output=True, text=True).stdout.strip()
        if origin != repo.git_url:
            print(f"[{repo.name}] cached clone points at {origin!r}; cloning afresh")
            _rmtree(target)

    if os.path.isdir(os.path.join(target, ".git")):
        print(f"[{repo.name}] updating {target} to {repo.git_url} ({repo.branch})")
        _git("-C", target, "fetch", "--depth", "1", "--filter=blob:none", "origin", repo.branch)
        _git("-C", target, "reset", "--hard", "FETCH_HEAD")
        _git("-C", target, "clean", "-ffdx")
    else:
        if os.path.exists(target):
            _rmtree(target)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        print(f"[{repo.name}] cloning {repo.git_url} ({repo.branch}) into {target}")
        _git("clone", "--depth", "1", "--filter=blob:none", "--sparse",
             "--branch", repo.branch, repo.git_url, target)
    _git("-C", target, "sparse-checkout", "set", *sparse_paths)
    return target


# --------------------------------------------------------------------------- #
#  Discovery
# --------------------------------------------------------------------------- #

def _find_images(event_dir):
    """Images at the top level of the directory (the Markdown links bare file names;
    subdirectories such as work/ hold intermediate files)."""
    return sorted(os.path.join(event_dir, n) for n in os.listdir(event_dir)
                  if n.lower().endswith(IMAGE_EXTENSIONS)
                  and os.path.isfile(os.path.join(event_dir, n)))


def _missing_image_refs(content_files, images):
    available = {os.path.basename(p) for p in images}
    warnings = []
    for cf in content_files:
        with open(cf.path, encoding="utf-8") as f:
            refs = IMAGE_REF_RE.findall(f.read())
        for ref in dict.fromkeys(refs):
            if ref not in available:
                warnings.append(f"{cf.olympiad}/{cf.event}/content_{cf.lang}.md references "
                                f"{ref}, which is not in the event directory")
    return warnings


def discover(checkout, repo):
    """The content files and images of the repository's listed directories.

    A listed directory or content file that does not exist is an error (a typo
    in rdf_problems.yaml must not silently drop an olympiad year).
    """
    result = Discovery()
    for d in repo.dirs:
        event_dir = os.path.join(checkout, *d.rel_path.split("/"))
        if not os.path.isdir(event_dir):
            result.errors.append(f"[{repo.name}] {d.rel_path}: directory not found "
                                 "(listed in rdf_problems.yaml)")
            continue
        found = []
        for lang, is_master in d.languages:
            path = os.path.join(event_dir, f"content_{lang}.md")
            if os.path.isfile(path):
                found.append(ContentFile(d.collection, d.dir_name, lang, is_master, path))
            else:
                result.errors.append(f"[{repo.name}] {d.rel_path}/content_{lang}.md not found")
        images = _find_images(event_dir)
        result.content_files.extend(found)
        result.images.extend(images)
        result.warnings.extend(_missing_image_refs(found, images))
    return result


# --------------------------------------------------------------------------- #
#  Conversion and images
# --------------------------------------------------------------------------- #

def load_converter(worksheet_root):
    """Import ``markdown_md_to_turtle`` from a worksheet-generation-with-llms checkout."""
    if not os.path.isfile(os.path.join(worksheet_root, "scripts", "markdown_proc", "mdchunk_reader.py")):
        raise RuntimeError(
            f"Markdown-to-Turtle converter not found under {worksheet_root}. Check out "
            "worksheet-generation-with-llms next to qualification-project or set "
            "WORKSHEET_GENERATION_ROOT.")
    if worksheet_root not in sys.path:
        sys.path.insert(0, worksheet_root)
    from scripts.markdown_proc.mdchunk_reader import markdown_md_to_turtle
    return markdown_md_to_turtle


def count_problems(ttl_path):
    from pyoxigraph import NamedNode, RdfFormat, parse

    rdf_type, problem = NamedNode(RDF_TYPE), NamedNode(ELIOZO_PROBLEM)
    return sum(1 for t in parse(path=ttl_path, format=RdfFormat.TURTLE)
               if t.predicate == rdf_type and t.object == problem)


def convert_all(content_files, output_dir, converter):
    """Write one TTL per content file into a freshly emptied output_dir.

    Returns a list of failure messages; a file that fails or yields no
    problems leaves no TTL behind, so load_rdf never sees a partial result.
    """
    os.makedirs(output_dir, exist_ok=True)
    for stale in glob(os.path.join(output_dir, "*.ttl")):
        os.remove(stale)

    failures = []
    written = {}
    for cf in content_files:
        if cf.ttl_name in written:
            failures.append(f"{cf.path}: output {cf.ttl_name} clashes with {written[cf.ttl_name]}")
            continue
        ttl_path = os.path.join(output_dir, cf.ttl_name)
        try:
            converter(cf.path, ttl_path, cf.lang, cf.is_master)
            n = count_problems(ttl_path)
        except Exception as exc:  # the converter can raise anything on bad Markdown
            n, error = 0, f"{type(exc).__name__}: {exc}"
        else:
            error = "no '# <lo-sample/> ...' problem headings found"
        if n == 0:
            if os.path.exists(ttl_path):
                os.remove(ttl_path)
            failures.append(f"{cf.path}: {error}")
            continue
        written[cf.ttl_name] = cf.path
        kind = "" if cf.is_master else "  (translation)"
        print(f"  {cf.ttl_name:36} {n:4} problems{kind}")
    return failures


def copy_images(images, dest_dir):
    """Copy images into one flat directory.

    Returns ``(copied, unchanged, conflicts)``. Files already identical in
    dest_dir are left alone; nothing is ever deleted from dest_dir.
    """
    os.makedirs(dest_dir, exist_ok=True)
    copied = unchanged = 0
    conflicts = []
    source_of = {}
    for src in images:
        name = os.path.basename(src)
        if name in source_of:
            if not filecmp.cmp(src, source_of[name], shallow=False):
                conflicts.append(f"{name}: {src} differs from {source_of[name]}, which was used")
            continue
        source_of[name] = src
        target = os.path.join(dest_dir, name)
        if os.path.isfile(target) and filecmp.cmp(src, target, shallow=False):
            unchanged += 1
            continue
        shutil.copy2(src, target)
        copied += 1
    return copied, unchanged, conflicts


# --------------------------------------------------------------------------- #
#  CLI
# --------------------------------------------------------------------------- #

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config", default=None,
                        help="Problem directory list (default: $ELIOZO_PROBLEM_CONFIG or "
                             "<worksheet-generation-with-llms>/" + CONFIG_REL_PATH.replace(os.sep, "/") + ")")
    parser.add_argument("--source", choices=["auto", "local", "git"], default="auto",
                        help="auto: local_checkout if present, else clone (default); "
                             "local: only local checkouts; git: always clone/update git_url")
    parser.add_argument("--output", default=PROBLEM_TTL_DIR,
                        help="Directory for the generated TTL files (default: %(default)s)")
    images = parser.add_mutually_exclusive_group()
    images.add_argument("--images-dir", default=os.environ.get("ELIOZO_IMAGES_DIR", DEFAULT_IMAGES_DIR),
                        help="Flat directory to copy problem images into (default: %(default)s)")
    images.add_argument("--no-images", action="store_true", help="Do not copy images")
    parser.add_argument("--images-only", action="store_true",
                        help="Only copy the images (no conversion; the TTL files are left alone)")
    args = parser.parse_args(argv)
    if args.images_only and args.no_images:
        parser.error("--images-only and --no-images exclude each other")

    try:
        worksheet_root = os.environ.get("WORKSHEET_GENERATION_ROOT", DEFAULT_WORKSHEET_ROOT)
        config = args.config or default_config_path(worksheet_root)
        print(f"problem directories: {config}")
        repos = load_config(config, worksheet_root)
        converter = None if args.images_only else load_converter(worksheet_root)
        found = Discovery()
        for repo in repos:
            checkout = resolve_checkout(repo, args.source)
            d = discover(checkout, repo)
            print(f"[{repo.name}] {len(d.content_files)} content file(s), {len(d.images)} image(s)")
            found.content_files.extend(d.content_files)
            found.images.extend(d.images)
            found.warnings.extend(d.warnings)
            found.errors.extend(d.errors)
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    failures = list(found.errors)
    if not args.images_only:
        print(f"converting {len(found.content_files)} file(s) into {args.output}")
        failures += convert_all(found.content_files, args.output, converter)

    if not args.no_images:
        copied, unchanged, conflicts = copy_images(found.images, args.images_dir)
        print(f"images: {copied} copied, {unchanged} unchanged -> {args.images_dir}")
        found.warnings.extend(conflicts)

    for w in found.warnings:
        print(f"warning: {w}", file=sys.stderr)
    for f in failures:
        print(f"FAILED: {f}", file=sys.stderr)
    if failures:
        print(f"{len(failures)} file(s) failed; see above", file=sys.stderr)
        return 1
    print("done." if args.images_only else "done. Now rebuild the store: python -m eliozo_dao.load_rdf")
    return 0


if __name__ == "__main__":
    sys.exit(main())
