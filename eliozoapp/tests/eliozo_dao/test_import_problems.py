"""Tests for eliozo_dao.import_problems (rdf_problems.yaml, discovery, images).

The tests run on a synthetic problem repository in tmp_path. The YAML reader
(problem_collections.py) and the converter come from the sibling
worksheet-generation-with-llms checkout; without it the tests are skipped.
"""

import os
import textwrap

import pytest

from eliozo_dao import import_problems as ip

pytestmark = pytest.mark.skipif(
    not os.path.isfile(os.path.join(ip.DEFAULT_WORKSHEET_ROOT, "scripts", "setup",
                                    "problem_collections.py")),
    reason="worksheet-generation-with-llms checkout not found")

PROBLEM_MD = """# <lo-sample/> LV.VOL.2025.9.1

Problem text.

![1. att.](LV.VOL.2025.9.1A.png)

![](LV.VOL.2025.9.1B.png)

## Atrisinājums

Solution text.
"""

CONFIG_YAML = """
defaults:
  repo: https://github.com/example/math
  branch: master
  base_path: problembase
  master: lv
collections:
  LV.VOL:
    years: 2024-2026
    skip: [2026]
    overrides:
      2025: {markdown: [en]}
      2024: {publish: false}
  LV.TST:
    years: 2015
"""


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


@pytest.fixture
def problem_repo(tmp_path):
    """<tmp>/math is the checkout; <tmp>/worksheet stands for the worksheet checkout."""
    math = tmp_path / "math"
    vol = math / "problembase" / "LV.VOL"
    _write(vol / "lv-vol-2025" / "content_lv.md", PROBLEM_MD)
    _write(vol / "lv-vol-2025" / "content_en.md", "# <lo-sample/> LV.VOL.2025.9.1\n\nEnglish.\n")
    _write(vol / "lv-vol-2025" / "content_lv2.md", "not a content file")
    (vol / "lv-vol-2025" / "LV.VOL.2025.9.1A.png").write_bytes(b"A")
    (vol / "lv-vol-2025" / "work" / "pages").mkdir(parents=True)
    (vol / "lv-vol-2025" / "work" / "pages" / "p001.png").write_bytes(b"page")
    _write(vol / "lv-vol-2024" / "content_lv.md", "not published")
    _write(vol / "lv-vol-2026" / "content_lv.md", "skipped year")
    tst = math / "problembase" / "LV.TST"
    _write(tst / "lv-tst-2015" / "content_lv.md", PROBLEM_MD.replace("LV.VOL.2025", "LV.TST.2015.9_12"))
    _write(tst / "_bak_2012" / "content_lv.md", "not in the naming convention")
    _write(tmp_path / "rdf_problems.yaml", CONFIG_YAML)
    return math


def _repos(problem_repo):
    return ip.load_config(str(problem_repo.parent / "rdf_problems.yaml"), ip.DEFAULT_WORKSHEET_ROOT)


def test_load_config_groups_published_dirs_by_repository(problem_repo):
    [repo] = _repos(problem_repo)

    assert (repo.name, repo.git_url, repo.branch) == (
        "example-math", "https://github.com/example/math.git", "master")
    assert repo.local_checkout == os.path.join(
        os.path.dirname(os.path.abspath(ip.DEFAULT_WORKSHEET_ROOT)), "math")
    assert [d.rel_path for d in repo.dirs] == [
        "problembase/LV.VOL/lv-vol-2025", "problembase/LV.TST/lv-tst-2015"]
    assert repo.sparse_paths == ["problembase/LV.TST", "problembase/LV.VOL"]


def test_load_config_rejects_a_missing_file(tmp_path):
    with pytest.raises(ValueError, match="not found"):
        ip.load_config(str(tmp_path / "absent.yaml"), ip.DEFAULT_WORKSHEET_ROOT)


def test_shipped_config_is_valid():
    repos = ip.load_config(ip.default_config_path(ip.DEFAULT_WORKSHEET_ROOT), ip.DEFAULT_WORKSHEET_ROOT)
    assert repos and all(r.git_url and r.dirs for r in repos)


def test_discover_takes_only_the_listed_dirs_and_languages(problem_repo):
    [repo] = _repos(problem_repo)
    found = ip.discover(str(problem_repo), repo)

    assert [(c.olympiad, c.event, c.lang, c.is_master) for c in found.content_files] == [
        ("LV.VOL", "lv-vol-2025", "lv", True),
        ("LV.VOL", "lv-vol-2025", "en", False),
        ("LV.TST", "lv-tst-2015", "lv", True),
    ]
    assert found.content_files[1].ttl_name == "lv-vol-2025-content_en.ttl"
    assert found.errors == []


def test_discover_copies_only_top_level_images(problem_repo):
    [repo] = _repos(problem_repo)
    found = ip.discover(str(problem_repo), repo)
    assert [os.path.basename(p) for p in found.images] == ["LV.VOL.2025.9.1A.png"]


def test_discover_warns_about_image_references_without_a_file(problem_repo):
    [repo] = _repos(problem_repo)
    found = ip.discover(str(problem_repo), repo)
    missing = sorted(w.split(" references ")[1].split(",")[0] for w in found.warnings)
    assert missing == ["LV.TST.2015.9_12.9.1A.png", "LV.TST.2015.9_12.9.1B.png", "LV.VOL.2025.9.1B.png"]


def test_discover_reports_listed_dirs_and_files_that_do_not_exist(problem_repo):
    _write(problem_repo.parent / "rdf_problems.yaml",
           CONFIG_YAML + "  LV.XYZ:\n    years: 2020\n")
    os.remove(problem_repo / "problembase" / "LV.VOL" / "lv-vol-2025" / "content_en.md")
    [repo] = _repos(problem_repo)
    found = ip.discover(str(problem_repo), repo)

    assert len(found.errors) == 2
    assert "content_en.md" in found.errors[0] and "lv-xyz-2020" in found.errors[1]


def _repo(checkout):
    return ip.RepoConfig(name="test", git_url=None, branch="master", local_checkout=str(checkout))


def test_resolve_checkout_uses_existing_local_checkout(problem_repo):
    assert ip.resolve_checkout(_repo(problem_repo), "auto") == str(problem_repo)


def test_resolve_checkout_local_mode_requires_the_checkout(tmp_path):
    with pytest.raises(RuntimeError, match="not found"):
        ip.resolve_checkout(_repo(tmp_path / "absent"), "local")


def test_copy_images_skips_identical_files_and_reports_conflicts(tmp_path):
    a1, a2, b = tmp_path / "e1" / "A.png", tmp_path / "e2" / "A.png", tmp_path / "e1" / "B.png"
    for path, data in [(a1, b"one"), (a2, b"two"), (b, b"bee")]:
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(data)
    dest = tmp_path / "images"

    copied, unchanged, conflicts = ip.copy_images([str(a1), str(a2), str(b)], str(dest))
    assert (copied, unchanged, len(conflicts)) == (2, 0, 1)
    assert (dest / "A.png").read_bytes() == b"one"

    copied, unchanged, _ = ip.copy_images([str(a1), str(b)], str(dest))
    assert (copied, unchanged) == (0, 2)


@pytest.mark.skipif(
    not os.path.isdir(os.path.join(ip.DEFAULT_WORKSHEET_ROOT, "scripts", "markdown_proc")),
    reason="worksheet-generation-with-llms checkout not found")
def test_convert_all_writes_ttl_and_rejects_files_without_problems(problem_repo, tmp_path):
    converter = ip.load_converter(ip.DEFAULT_WORKSHEET_ROOT)
    event_dir = problem_repo / "problembase" / "LV.VOL" / "lv-vol-2025"
    not_found = tmp_path / "404" / "content_lv.md"
    _write(not_found, "404: Not Found")
    files = [
        ip.ContentFile("LV.VOL", "lv-vol-2025", "lv", True, str(event_dir / "content_lv.md")),
        ip.ContentFile("LV.VOL", "lv-vol-2026", "lv", True, str(not_found)),
    ]
    out = tmp_path / "ttl"
    out.mkdir()
    (out / "stale-content_lv.ttl").write_text("stale", encoding="utf-8")

    failures = ip.convert_all(files, str(out), converter)

    assert sorted(os.listdir(out)) == ["lv-vol-2025-content_lv.ttl"]
    assert ip.count_problems(str(out / "lv-vol-2025-content_lv.ttl")) == 1
    assert len(failures) == 1 and "404" in failures[0]
