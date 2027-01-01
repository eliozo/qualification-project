"""/concepts lists (in the UI language) the whole concept vocabulary; a problem page shows its statementConcept."""

import re

import pytest

CONCEPTS_TTL = """
@prefix eliozo: <http://www.dudajevagatve.lv/eliozo#> .

eliozo:TRM_Sets a eliozo:Concept ; eliozo:conceptID "TRM_Sets"@en ; eliozo:sorter_L1 10 ; eliozo:sorter_L2 0 ;
    eliozo:termLV "Kopas"@lv ; eliozo:termEN "Sets"@en ; eliozo:descLV "Par kopām"@lv .
eliozo:TRM_Divisibility a eliozo:Concept ; eliozo:conceptID "TRM_Divisibility"@en ;
    eliozo:sorter_L1 2 ; eliozo:sorter_L2 0 ; eliozo:termLV "Dalāmība"@lv ; eliozo:termEN "Divisibility"@en .
eliozo:TRM_PrimeNumbers a eliozo:Concept ; eliozo:conceptID "TRM_PrimeNumbers"@en ;
    eliozo:sorter_L1 2 ; eliozo:sorter_L2 2 ; eliozo:termLV "Pirmskaitļi"@lv ; eliozo:termEN "Prime numbers"@en ;
    eliozo:termLT "Pirminiai skaičiai"@lt ; eliozo:descEN "If $1<b<p$, then"@en ;
    eliozo:descLV "Apraksts"@lv ; eliozo:descLT "Aprašymas"@lt .
eliozo:TRM_GCD a eliozo:Concept ; eliozo:conceptID "TRM_GCD"@en ;
    eliozo:sorter_L1 2 ; eliozo:sorter_L2 6 ; eliozo:termLV "LKD"@lv ; eliozo:termEN "GCD"@en ;
    eliozo:descEN "See TRM_PrimeNumbers, TRM_Sets. Not TRM_Missing."@en ; eliozo:descLV "Sk. TRM_PrimeNumbers."@lv .
eliozo:LV.AMO.2011.7.1 a eliozo:Problem ; eliozo:problemID "LV.AMO.2011.7.1" ;
    eliozo:problemTextHtml "<p>Teksts</p>"@lv ; eliozo:statementConcept eliozo:TRM_PrimeNumbers ;
    eliozo:problemSolution eliozo:SOLN.LV.AMO.2011.7.1.SUB1 .
eliozo:LV.AMO.2012.7.1 a eliozo:Problem ; eliozo:problemID "LV.AMO.2012.7.1" ;
    eliozo:problemTextHtml "<p>Teksts</p>"@lv ; eliozo:statementConcept eliozo:TRM_PrimeNumbers .
eliozo:LV.AMO.2011.7.1 eliozo:problemSolution eliozo:SOLN.LV.AMO.2011.7.1.SUB2 .
eliozo:SOLN.LV.AMO.2011.7.1.SUB1 a eliozo:Solution ; eliozo:solutionID "SOLN.LV.AMO.2011.7.1.SUB1" ;
    eliozo:solutionNum 1 ; eliozo:solutionTextHtml "<p>Pirmais</p>"@lv ; eliozo:solutionConcept eliozo:TRM_GCD .
eliozo:SOLN.LV.AMO.2011.7.1.SUB2 a eliozo:Solution ; eliozo:solutionID "SOLN.LV.AMO.2011.7.1.SUB2" ;
    eliozo:solutionNum 2 ; eliozo:solutionTextHtml "<p>Otrais</p>"@lv ;
    eliozo:solutionConcept eliozo:TRM_GCD, eliozo:TRM_PrimeNumbers .
"""


@pytest.fixture
def client(monkeypatch):
    from pyoxigraph import RdfFormat, Store

    import eliozo
    import eliozo_dao

    store = Store()
    store.load(input=CONCEPTS_TTL, format=RdfFormat.TURTLE)
    monkeypatch.setattr(eliozo_dao, "_store", store, raising=False)
    return eliozo.create_app({'TESTING': True}).test_client()


def _sections(client, lang, url='/concepts'):
    """[(id, heading, [concept titles])] of the accordion."""
    with client.session_transaction() as s:
        s['lang'] = lang
    html = client.get(url).get_data(as_text=True)
    assert 'panel-collapse collapse in' not in html      # all closed initially
    parts = re.split(r'<div class="panel panel-default" id="([^"]+)">', html)[1:]
    return [(section, re.search(r'<h3 class="problem">(.*?)</h3>', part, re.S).group(1),
             [_title(cell) for cell in re.findall(r'<tr class="(?:odd|even)"[^>]*>\s*<td>(.*?)</td>', part, re.S)])
            for section, part in zip(parts[::2], parts[1::2])]


def _rows(client, lang, url='/concepts'):
    with client.session_transaction() as s:
        s['lang'] = lang
    response = client.get(url)
    assert response.status_code == 200
    html = response.get_data(as_text=True)
    headers = re.findall(r'<th>(.*?)</th>', html)[:2]
    rows = [re.findall(r'<td>(.*?)</td>', row, re.S)
            for row in re.findall(r'<tr class="(?:odd|even)"[^>]*>(.*?)</tr>', html, re.S)]
    assert all(len(row) == len(headers) == 2 for row in rows)
    return headers, rows


def _title(cell):
    return re.sub(r'<[^>]+>', '', cell.split('<br')[0]).strip()


def test_concepts_by_group(client):
    assert _sections(client, 'en') == [
        ('TRM_Divisibility', 'Divisibility', ['Prime numbers', 'GCD']), ('TRM_Sets', 'Sets', [])]
    assert _sections(client, 'lv')[0][1] == 'Dalāmība (Divisibility)'


def test_group_scope_note_is_not_shown(client):
    with client.session_transaction() as s:
        s['lang'] = 'lv'
    html = client.get('/concepts').get_data(as_text=True)
    assert 'Par kopām' not in html      # the scope note of the group
    assert 'Apraksts' in html           # the definition of a concept


def test_concepts_by_letter(client):
    url = '/concepts?order=alphabet'
    assert _sections(client, 'en', url) == [('G', 'G', ['GCD']), ('P', 'P', ['Prime numbers'])]
    assert _sections(client, 'lv', url) == [
        ('L', 'L', ['LKD (GCD)']), ('P', 'P', ['Pirmskaitļi (Prime numbers)'])]


@pytest.mark.parametrize('lang, url, description', [
    ('en', '/concepts', 'See <a href="#TRM_PrimeNumbers">Prime numbers</a>, <a href="#TRM_Sets">Sets</a>. Not TRM_Missing.'),
    ('lv', '/concepts', 'Sk. <a href="#TRM_PrimeNumbers">Pirmskaitļi</a>.'),
    # Groups are not in the alphabetical list
    ('en', '/concepts?order=alphabet',
     'See <a href="#TRM_PrimeNumbers">Prime numbers</a>, <a href="/concepts#TRM_Sets">Sets</a>. Not TRM_Missing.'),
    ('en', '/concepts?order=alphabet&solutions=1',
     'See <a href="#TRM_PrimeNumbers">Prime numbers</a>, <a href="/concepts?solutions=1#TRM_Sets">Sets</a>. Not TRM_Missing.'),
])
def test_concept_ids_in_descriptions_are_links(client, lang, url, description):
    _, rows = _rows(client, lang, url)
    gcd = next(row[0] for row in rows if 'GCD' in _title(row[0]))
    assert '<small>%s</small>' % description in gcd
    assert client.get(url).get_data(as_text=True).count('id="TRM_PrimeNumbers"') == 1      # the target of the link


def test_order_buttons(client):
    for url, active in (('/concepts', 'Grupās'), ('/concepts?order=alphabet', 'Pēc alfabēta')):
        html = client.get(url).get_data(as_text=True)
        buttons = re.findall(r'<a class="btn btn-xs (btn-\w+)"\s*href="(/concepts[^"]*)">(.*?)</a>', html)
        assert [(href, name) for _, href, name in buttons] == [
            ('/concepts', 'Grupās'), ('/concepts?order=alphabet', 'Pēc alfabēta')]
        assert [name for style, _, name in buttons if style == 'btn-primary'] == [active]


def test_alphabetical_order():
    import eliozo  # noqa: F401  (first: the blueprints and eliozo import each other)
    from blueprints.indexes import alphabetKey
    words = ['Šķēlums', 'Ģeometrija', 'Skaitlis', 'Ēģiptes daļas', 'Ciparu summa', 'Grafs', 'Cipars', 'Eksistence']
    assert sorted(words, key=lambda w: alphabetKey(w, 'lv')) == [
        'Cipars', 'Ciparu summa', 'Eksistence', 'Ēģiptes daļas', 'Grafs', 'Ģeometrija', 'Skaitlis', 'Šķēlums']


def test_solutions_are_hidden_by_default(client):
    for url in ('/concepts', '/concepts?order=alphabet'):
        _, rows = _rows(client, 'en', url)
        links = {_title(row[0]): re.findall(r'>([^<]+)</a>', row[1]) for row in rows}
        assert links == {'Prime numbers': ['LV.AMO.2011.7.1', 'LV.AMO.2012.7.1'], 'GCD': []}


@pytest.mark.parametrize('url, toggled, by_group, alphabetical', [
    ('/concepts', '/concepts?solutions=1', '/concepts', '/concepts?order=alphabet'),
    ('/concepts?order=alphabet&solutions=1', '/concepts?order=alphabet',
     '/concepts?solutions=1', '/concepts?order=alphabet&solutions=1'),
])
def test_solutions_checkbox(client, url, toggled, by_group, alphabetical):
    html = client.get(url).get_data(as_text=True).replace('&amp;', '&')
    box = re.search(r'<input type="checkbox"[^>]*>', html).group(0)
    assert (' checked' in box) == ('solutions=1' in url)
    assert 'data-url="%s"' % toggled in box
    # The buttons keep the choice
    assert re.findall(r'<a class="btn btn-xs btn-\w+"\s*href="(/concepts[^"]*)"', html) == [by_group, alphabetical]


def test_statement_problems_come_before_solutions(client):
    _, rows = _rows(client, 'en', '/concepts?solutions=1')
    links = [re.findall(r'href="([^"]+)">([^<]+)</a>', row[1]) for row in rows]
    url = '/problem?problemid='
    assert links == [
        [(url + 'LV.AMO.2011.7.1', 'LV.AMO.2011.7.1'), (url + 'LV.AMO.2012.7.1', 'LV.AMO.2012.7.1'),
         (url + 'LV.AMO.2011.7.1#S2', 'LV.AMO.2011.7.1#S2')],
        [(url + 'LV.AMO.2011.7.1#S1', 'LV.AMO.2011.7.1#S1'), (url + 'LV.AMO.2011.7.1#S2', 'LV.AMO.2011.7.1#S2')],
    ]
    # Only the solutions are in the smaller font
    assert re.search(r'<small>(.*?)</small>', rows[0][1], re.S).group(1).count('<a') == 1


def test_problem_links_to_each_solution_without_showing_it(client):
    html = client.get('/problem?problemid=LV.AMO.2011.7.1').get_data(as_text=True)
    notes = re.findall(r'<a class="match-note solution-note" id="(S\d)"\s*href="([^"]+)">\s*(.*?)</a>', html, re.S)
    assert notes == [('S%d' % n, '/problem_solution?problemid=LV.AMO.2011.7.1#S%d' % n,
                      'Atrasts %d. atrisinājumā' % n) for n in (1, 2)]
    assert 'Otrais' not in html
    assert 'solution-note' not in client.get('/problem?problemid=LV.AMO.2012.7.1').get_data(as_text=True)


def test_solutions_have_anchors(client):
    html = client.get('/problem_solution?problemid=LV.AMO.2011.7.1').get_data(as_text=True)
    assert re.findall(r'solution-container" id="(S\d)"', html) == ['S1', 'S2']


@pytest.mark.parametrize('lang, headers, title, description', [
    ('en', ['Concept', 'Problems'], 'Prime numbers', 'If <span class=\'math inline\'>\\(1&lt;b&lt;p\\)</span>, then'),
    ('lv', ['Jēdziens', 'Uzdevumi'], 'Pirmskaitļi (Prime numbers)', 'Apraksts'),
    ('lt', ['Sąvoka', 'Uždaviniai'], 'Pirminiai skaičiai (Prime numbers)', 'Aprašymas'),
])
def test_table_follows_ui_language(client, lang, headers, title, description):
    actual_headers, rows = _rows(client, lang)
    assert actual_headers == headers
    assert _title(rows[0][0]) == title
    assert '<small>%s</small>' % description in rows[0][0]


def test_problem_shows_statement_concept_only(client):
    html = client.get('/problem?problemid=LV.AMO.2011.7.1').get_data(as_text=True)
    assert 'PrimeNumbers' in html
    assert 'eliozo#TRM' not in html
    assert 'GCD' not in html
