"""/concepts lists the whole concept vocabulary; a problem page shows its statementConcept."""

import re

import pytest

CONCEPTS_TTL = """
@prefix eliozo: <http://www.dudajevagatve.lv/eliozo#> .

eliozo:TRM_Sets a eliozo:Concept ; eliozo:conceptID "TRM_Sets"@en ; eliozo:sorter_L1 10 ; eliozo:sorter_L2 0 ;
    eliozo:termLV "Kopas"@lv ; eliozo:termEN "Sets"@en ; eliozo:descLV "Par kopām"@lv .
eliozo:TRM_Divisibility a eliozo:Concept ; eliozo:conceptID "TRM_Divisibility"@en ;
    eliozo:sorter_L1 2 ; eliozo:sorter_L2 0 ; eliozo:termLV "Dalāmība"@lv ; eliozo:termEN "Divisibility"@en .
eliozo:TRM_PrimeNumbers a eliozo:Concept ; eliozo:conceptID "TRM_PrimeNumbers"@en ;
    eliozo:sorter_L1 2 ; eliozo:sorter_L2 2 ; eliozo:termLV "Pirmskaitļi"@lv ; eliozo:termEN "Prime numbers"@en .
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


def test_all_concepts_in_sheet_order(client):
    response = client.get('/concepts')
    assert response.status_code == 200
    rows = re.findall(r'<tr class="(?:odd|even)">(.*?)</tr>', response.get_data(as_text=True), re.S)
    names = [re.sub(r'<[^>]+>', '', re.search(r'<td>(.*?)</td>', row, re.S).group(1)) for row in rows]
    assert names == ['Divisibility', 'Prime numbers', 'GCD', 'Sets']
    assert [len(re.findall(r'problemid=', row)) for row in rows] == [0, 2, 0, 0]


def test_problem_shows_statement_concept_only(client):
    html = client.get('/problem?problemid=LV.AMO.2011.7.1').get_data(as_text=True)
    assert 'PrimeNumbers' in html
    assert 'eliozo#TRM' not in html
    assert 'GCD' not in html
