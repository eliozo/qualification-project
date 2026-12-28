"""Tests for the ontology documentation under ``eliozo/content/ontology*`` and the
"About the project" / "About Advanced Search" documents next to it.

Every document must exist in all three languages, render and link only to pages
that exist. The SPARQL examples are not embedded in the documents: they are
presets of the advanced search (``sparql_presets/40_ontology.yaml``), linked as
``/advanced_search?queryLabel=...``; the presets themselves are checked in
test_advanced_search_page.py.
"""

import glob
import os
import re

import pytest

CONTENT_ROOT = os.path.join(os.path.dirname(__file__), '..', 'eliozo', 'content')
LANGS = ('en', 'lv', 'lt')
DOCS = sorted([os.path.basename(d) for d in glob.glob(os.path.join(CONTENT_ROOT, 'ontology*'))
               if os.path.isdir(d)] + ['about_advanced_search', 'about_project'])
LINK_RE = re.compile(r'\]\((/[^)\s]*)\)')
QUERY_LABEL_RE = re.compile(r'\]\(/advanced_search\?queryLabel=([^)\s&#]+)\)')


def _text(doc, lang):
    with open(os.path.join(CONTENT_ROOT, doc, 'content_%s.md' % lang), encoding='utf-8') as f:
        return f.read()


def _sparql_examples(text):
    """The indented code blocks that contain a SELECT query."""
    blocks, current = [], []
    for line in text.split('\n') + ['end']:
        if line.startswith('    '):
            current.append(line[4:])
        elif line.strip():
            if current:
                blocks.append('\n'.join(current))
            current = []
    return [b for b in blocks if 'SELECT' in b]


@pytest.fixture
def client():
    import eliozo
    return eliozo.create_app({'TESTING': True}).test_client()


def _set_lang(client, lang):
    with client.session_transaction() as s:
        s['lang'] = lang


def test_all_metadata_types_are_documented():
    assert DOCS == ['about_advanced_search', 'about_project', 'ontology', 'ontology_concepts', 'ontology_genres', 'ontology_hint_types',
                    'ontology_hints', 'ontology_methods', 'ontology_models', 'ontology_olympiads',
                    'ontology_question_types', 'ontology_response_types', 'ontology_topics']


def _math_problems(text):
    """Misuses of "$" in a Markdown document (an empty list if there are none).

    Formulas are allowed: ``$...$`` inline and ``$$...$$`` displayed. A "$" that
    does not delimit a formula would make mathBeautify typeset ordinary text:

    * an unpaired "$" in a paragraph, list item or table row;
    * a "$" next to a space inside the formula ("costs 5$ or 6$ now");
    * a "$" in a code block or in `code`, where it has to be shown literally
      (write it as ``&#36;`` in an HTML ``<code>`` element).
    """
    problems = []
    prose = []
    for line in text.split('\n'):
        if line.startswith('    ') and '$' in line:
            problems.append('"$" in a code block: %s' % line.strip())
        # Table rows and list items are checked separately, so that two
        # unpaired dollars do not make a pair.
        if line.startswith('    '):
            line = ''
        prose.append('\n\n' + line if re.match(r'\s*(\||[-*] |\d+\. |#)', line) else line)
    for block in re.split(r'\n\s*\n', '\n'.join(prose)):
        for code in re.findall(r'`[^`]*`', block):
            if '$' in code:
                problems.append('"$" in code: %s' % code)
        block = re.sub(r'`[^`]*`', '', block)
        block = re.sub(r'\$\$[^$]+\$\$', '', block)
        for formula in re.findall(r'\$([^$]+)\$', block):
            if formula != formula.strip():
                problems.append('space next to "$": $%s$' % formula)
        if '$' in re.sub(r'\$[^$]+\$', '', block):
            problems.append('unpaired "$": %s' % block.strip())
    return problems


@pytest.mark.parametrize('doc', DOCS)
@pytest.mark.parametrize('lang', LANGS)
def test_document_exists_and_its_math_is_well_formed(doc, lang):
    assert _math_problems(_text(doc, lang)) == []


@pytest.mark.parametrize('text', [
    'for every $n$ there is\nan $m > n$',
    '$$\n\\frac{1}{2}\n$$',
    '| "which $n$?" | `QTY_FindAll` | each $n$ |',
    'no formulas at all',
])
def test_math_check_accepts_formulas(text):
    assert _math_problems(text) == []


@pytest.mark.parametrize('text', [
    'a price of 5$ only',
    'from 5$ to 6$ each',
    '- item $n\n- item m$',
    '| $n | m$ |\n| $k |',
    'a regex `\\d+$` in code',
    '    SELECT $x WHERE',
])
def test_math_check_rejects_stray_dollars(text):
    assert _math_problems(text) != []


def test_formulas_reach_mathjax(client):
    _set_lang(client, 'lv')
    html = client.get('/content/ontology_question_types').get_data(as_text=True)
    assert r"<span class='math inline'>\(n\)</span>" in html
    assert '$n$' not in html and 'LATEX_PH' not in html


@pytest.mark.parametrize('doc', DOCS)
@pytest.mark.parametrize('lang', LANGS)
def test_no_embedded_sparql_examples(doc, lang):
    # Examples belong in sparql_presets/40_ontology.yaml, linked by queryLabel.
    assert _sparql_examples(_text(doc, lang)) == []


@pytest.mark.parametrize('doc', DOCS)
@pytest.mark.parametrize('lang', LANGS)
def test_query_links_name_existing_presets(doc, lang):
    from blueprints.advanced_search import load_presets, preset_by_label
    menu, queries = load_presets(lang)
    for label in QUERY_LABEL_RE.findall(_text(doc, lang)):
        assert preset_by_label(menu, queries, label) is not None, (doc, lang, label)


def test_languages_link_the_same_examples():
    for doc in DOCS:
        labels = {lang: sorted(set(QUERY_LABEL_RE.findall(_text(doc, lang)))) for lang in LANGS}
        assert labels['en'] == labels['lv'] == labels['lt'], (doc, labels)


@pytest.mark.parametrize('lang', LANGS)
def test_pages_render_and_links_resolve(client, lang):
    _set_lang(client, lang)
    links = set()
    for doc in DOCS:
        response = client.get('/content/%s' % doc)
        assert response.status_code == 200
        links.update(LINK_RE.findall(_text(doc, lang)))
    # Documents and images are fetched; the browse pages (/topics, ...) need
    # the real problem base, so for them it is enough that the route exists.
    urls = client.application.url_map.bind('localhost')
    for link in sorted(links):
        if link.startswith('/content/'):
            assert client.get(link).status_code == 200, link
        else:
            urls.match(link.split('?')[0])


@pytest.mark.parametrize('path', ['/ontology', '/content/ontology_topics'])
def test_breadcrumb_goes_through_ontology(client, path):
    _set_lang(client, 'en')
    html = client.get(path).get_data(as_text=True)
    assert re.search(r'Info\s*&gt;\s*Ontology\s*&gt;', html)


@pytest.mark.parametrize('path', ['/content/about_project', '/content/about_advanced_search'])
def test_about_pages_sit_directly_under_info(client, path):
    _set_lang(client, 'en')
    html = client.get(path).get_data(as_text=True)
    assert re.search(r'Info\s*&gt;\s*<a href="%s">\s*<b>' % path, html)


def test_ontology_page_shows_the_diagram(client):
    html = client.get('/ontology').get_data(as_text=True)
    assert 'src="/content/ontology/klasifikatoru_attiecibu_grafs.svg"' in html
    response = client.get('/content/ontology/klasifikatoru_attiecibu_grafs.svg')
    assert response.status_code == 200
    assert response.mimetype == 'image/svg+xml'


@pytest.mark.parametrize('path', [
    '/content/ontology/content_en.md',
    '/content/ontology/missing.svg',
    '/content/ontology/..%2F..%2F__init__.py',
    '/content/no_such_doc/klasifikatoru_attiecibu_grafs.svg',
])
def test_content_file_route_serves_only_existing_images(client, path):
    assert client.get(path).status_code == 404


def test_advanced_search_links_to_its_help(client):
    html = client.get('/advanced_search').get_data(as_text=True)
    assert 'class="ontology-help" href="/content/about_advanced_search"' in html
    assert 'blue_question_mark.png' in html
