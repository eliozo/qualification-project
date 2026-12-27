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
    eliozo:sorter_L1 2 ; eliozo:sorter_L2 6 ; eliozo:termLV "LKD"@lv ; eliozo:termEN "GCD"@en .
eliozo:LV.AMO.2011.7.1 a eliozo:Problem ; eliozo:problemID "LV.AMO.2011.7.1" ;
    eliozo:problemTextHtml "<p>Teksts</p>"@lv ; eliozo:statementConcept eliozo:TRM_PrimeNumbers ;
    eliozo:problemSolution eliozo:SOLN.LV.AMO.2011.7.1.SUB1 .
eliozo:LV.AMO.2012.7.1 a eliozo:Problem ; eliozo:problemID "LV.AMO.2012.7.1" ;
    eliozo:problemTextHtml "<p>Teksts</p>"@lv ; eliozo:statementConcept eliozo:TRM_PrimeNumbers .
eliozo:SOLN.LV.AMO.2011.7.1.SUB1 eliozo:solutionConcept eliozo:TRM_GCD .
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


def _rows(client, lang):
    with client.session_transaction() as s:
        s['lang'] = lang
    response = client.get('/concepts')
    assert response.status_code == 200
    html = response.get_data(as_text=True)
    headers = re.findall(r'<th>(.*?)</th>', html)
    rows = [re.findall(r'<td>(.*?)</td>', row, re.S)
            for row in re.findall(r'<tr class="(?:odd|even)">(.*?)</tr>', html, re.S)]
    assert all(len(row) == len(headers) == 2 for row in rows)
    return headers, rows


def _title(cell):
    return re.sub(r'<[^>]+>', '', cell.split('<br')[0]).strip()


def test_all_concepts_in_sheet_order(client):
    _, rows = _rows(client, 'en')
    assert [_title(row[0]) for row in rows] == ['Divisibility', 'Prime numbers', 'GCD', 'Sets']
    assert [row[1].count('problemid=') for row in rows] == [0, 2, 0, 0]


@pytest.mark.parametrize('lang, headers, title, description', [
    ('en', ['Concept', 'Problems'], 'Prime numbers', 'If <span class=\'math inline\'>\\(1&lt;b&lt;p\\)</span>, then'),
    ('lv', ['Jēdziens', 'Uzdevumi'], 'Pirmskaitļi (Prime numbers)', 'Apraksts'),
    ('lt', ['Sąvoka', 'Uždaviniai'], 'Pirminiai skaičiai (Prime numbers)', 'Aprašymas'),
])
def test_table_follows_ui_language(client, lang, headers, title, description):
    actual_headers, rows = _rows(client, lang)
    assert actual_headers == headers
    assert _title(rows[1][0]) == title
    assert '<small>%s</small>' % description in rows[1][0]


def test_problem_shows_statement_concept_only(client):
    html = client.get('/problem?problemid=LV.AMO.2011.7.1').get_data(as_text=True)
    assert 'PrimeNumbers' in html
    assert 'eliozo#TRM' not in html
    assert 'GCD' not in html
