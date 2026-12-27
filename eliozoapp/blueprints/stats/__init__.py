from eliozo import mathBeautify
from flask import Blueprint, render_template, json
from eliozo_dao.stats_repository import (
    getSPARQLProblemCounts,
    getSPARQLProblemSolvedCounts,
    getSPARQLValueDistribution,
    getSPARQLUsedValues,
    getSPARQLTaxonomyValues
)


stats_bp = Blueprint('stats_bp', __name__)

@stats_bp.route('/problem_counts', methods=['GET', 'POST'])
def getProblemCounts():
    olympiads = ['LV.SOL', 'LV.NOL', 'LV.VOL', 'LV.AMO', 
                 'WW.IMOSHL']    
    
    x = getSPARQLProblemCounts()
    probCounts = json.loads(x)

    all_counts = dict()
    for item in probCounts['results']['bindings']:
        country = item['country']['value']
        code = item['code']['value']
        olympiadName = item['olympiadName']['value']
        entered = int(item['ProblemCount']['value'])
        all_counts[f'{country}.{code}'] = {'lv':olympiadName, 'entered': entered, 'solved': 0}


    x = getSPARQLProblemSolvedCounts()
    probSolvedCounts = json.loads(x)
    for item in probSolvedCounts['results']['bindings']:
        country = item['country']['value']
        code = item['code']['value']
        solved = int(item['ProblemCount']['value'])
        all_counts[f'{country}.{code}']['solved'] = solved

    template_context = {
        'olympiads': olympiads,
        'all_counts': all_counts,
        'active': 'statistics',
        'navlinks': [
            {'title':'Statistics'}, 
            {'url':'stats_bp.getProblemCounts', 'title':'Problem Count'}
        ],
        'title': 'Problem Count'
    }

    return render_template('stats_problemcounts.html', **template_context)


# Rows that are always shown in the property tables, even without problems.
# Any other olympiad found in the store gets its own row after LATVIAN_OLYMPIADS.
LATVIAN_OLYMPIADS = ['LV.AMO', 'LV.SOL', 'LV.NOL', 'LV.VOL', 'LV.TST']
CONTESTS = 'Contest'    # eliozo:olympiadType of non-olympiad contests
BOOKS = 'Book'          # eliozo:olympiadType of textbook problems
OTHER = 'Other'         # problems that fit no other row

PROPERTIES = ['questionType', 'domain', 'subdomain', 'topic', 'method', 'statementConcept',
              'olympiad', 'suggestedGrade']

# suggestedGrade has no taxonomy in the RDF data; these are the school grades.
SCHOOL_GRADES = {str(grade) for grade in range(1, 13)}


def _bindings(resultStr):
    return json.loads(resultStr)['results']['bindings']


def _collection(item):
    """The table row to which a group of problems belongs."""
    olympiadType = item.get('olympiadType', {}).get('value')
    if olympiadType in (CONTESTS, BOOKS):
        return olympiadType
    if 'country' in item and 'code' in item:
        return f"{item['country']['value']}.{item['code']['value']}"
    return OTHER


def _valueNames(resultStr):
    """Values without namespace: some properties store IRIs, others plain names."""
    return {item['value']['value'].rsplit('#', 1)[-1] for item in _bindings(resultStr)}


def _propertyStatistics(prop):
    # collection -> number of problems with 0, 1, 2 and 3+ values
    counts = {name: [0, 0, 0, 0] for name in LATVIAN_OLYMPIADS + [CONTESTS, BOOKS]}
    for item in _bindings(getSPARQLValueDistribution(prop)):
        row = counts.setdefault(_collection(item), [0, 0, 0, 0])
        row[min(int(item['valueCount']['value']), 3)] += int(item['ProblemCount']['value'])

    last = [CONTESTS, BOOKS, OTHER]
    others = sorted(name for name in counts if name not in LATVIAN_OLYMPIADS + last)
    order = LATVIAN_OLYMPIADS + others + [name for name in last if name in counts]

    used = _valueNames(getSPARQLUsedValues(prop))
    if prop == 'suggestedGrade':
        taxonomy = SCHOOL_GRADES
    else:
        taxonomy = _valueNames(getSPARQLTaxonomyValues(prop))
    return {
        'name': prop,
        'rows': [(name, counts[name]) for name in order],
        'taxonomy_values': len(taxonomy),
        'taxonomy_values_used': len(used & taxonomy),
        'other_values_used': len(used - taxonomy),
    }


@stats_bp.route('/property_counts', methods=['GET', 'POST'])
def getPropertyCounts():
    template_context = {
        'properties': [_propertyStatistics(prop) for prop in PROPERTIES],
        'navlinks': [
            {'title':'Statistics'}, 
            {'url':'stats_bp.getPropertyCounts', 'title':'Property Count'}
        ],
        'title': 'Property Count'
    }
    return render_template('stats_propertycounts.html', **template_context)


@stats_bp.route('/results', methods=['GET', 'POST'])
def getResults():
    template_context = {
        'active': 'statistics',
        'navlinks': [
            {'title':'Statistics'}, 
            {'url':'stats_bp.getResults', 'title':'Result Summary'}
        ],
        'title': 'Result Summary'
    }

    return render_template('stats_results.html', **template_context)



