"""The /property_counts page: one table per metadata property over all problems."""

import pytest
from pyoxigraph import RdfFormat, Store

TTL = """
@prefix eliozo: <http://www.dudajevagatve.lv/eliozo#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

eliozo:Alg a eliozo:Domain .
eliozo:NT a eliozo:Domain .
eliozo:DOM_Divisibility a eliozo:Domain ; skos:broader eliozo:NT .
eliozo:QTY_Prove a eliozo:Question .
eliozo:T1 a eliozo:Topic . eliozo:T2 a eliozo:Topic . eliozo:T3 a eliozo:Topic .
eliozo:T4 a eliozo:Topic . eliozo:T5 a eliozo:Topic .
eliozo:TRM_Group a eliozo:Concept ; eliozo:assignable false .
eliozo:TRM_A a eliozo:Concept . eliozo:TRM_B a eliozo:Concept .

eliozo:P1 a eliozo:Problem ; eliozo:country "LV" ; eliozo:olympiadCode "AMO" ;
    eliozo:olympiadType "RegionalOrOpen" ; eliozo:domain "Alg", "NT" ;
    eliozo:questionType "QTY_Prove" ; eliozo:suggestedGrade 9 ;
    eliozo:topic eliozo:T1, eliozo:T2, eliozo:T3, eliozo:T4 .
eliozo:P2 a eliozo:Problem ; eliozo:country "LV" ; eliozo:olympiadCode "TST" ;
    eliozo:olympiadType "TeamSelection" ; eliozo:questionType "Prove" ;
    eliozo:topic eliozo:T1, eliozo:Unknown .
eliozo:P3 a eliozo:Problem ; eliozo:country "WW" ; eliozo:olympiadCode "IMOSHL" ;
    eliozo:olympiadType "International" ; eliozo:topic eliozo:T1 .
eliozo:P4 a eliozo:Problem ; eliozo:statementConcept eliozo:TRM_A ; eliozo:olympiadType "Book" ; eliozo:domain "NT" .
eliozo:P5 a eliozo:Problem ; eliozo:country "LT" ; eliozo:olympiadCode "VILNIUS" ;
    eliozo:olympiadType "Contest" .
eliozo:P6 a eliozo:Problem .
"""


@pytest.fixture
def stats(monkeypatch):
    import eliozo_dao
    store = Store()
    store.load(TTL.encode('utf-8'), format=RdfFormat.TURTLE)
    monkeypatch.setattr(eliozo_dao, '_store', store)
    import eliozo  # noqa: F401  (first: the blueprints and eliozo import each other)
    from blueprints.stats import _propertyStatistics
    return _propertyStatistics


def test_rows_cover_all_problems(stats):
    topic = stats('topic')
    assert [name for name, _ in topic['rows']] == [
        'LV.AMO', 'LV.SOL', 'LV.NOL', 'LV.VOL', 'LV.TST', 'WW.IMOSHL', 'Contest', 'Book', 'Other']
    rows = dict(topic['rows'])
    assert rows['LV.AMO'] == [0, 0, 0, 1]       # 4 values count as 3+
    assert rows['LV.TST'] == [0, 0, 1, 0]
    assert rows['WW.IMOSHL'] == [0, 1, 0, 0]
    assert rows['Contest'] == rows['Book'] == rows['Other'] == [1, 0, 0, 0]
    assert sum(sum(counts) for counts in rows.values()) == 6


def _values(s):
    return s['taxonomy_values'], s['taxonomy_values_used'], s['other_values_used']


def test_taxonomy_values(stats):
    assert _values(stats('topic')) == (5, 4, 1)
    assert _values(stats('questionType')) == (1, 1, 1)      # stored as literals
    assert _values(stats('domain')) == (2, 2, 0)            # top level only
    assert _values(stats('subdomain')) == (1, 0, 0)
    assert _values(stats('statementConcept')) == (2, 1, 0)  # without the groups
    assert _values(stats('suggestedGrade')) == (12, 1, 0)
