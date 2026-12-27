from eliozo_dao import sparql_query


def getSPARQLProblemCounts():
    query = """PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
PREFIX eliozo: <http://www.dudajevagatve.lv/eliozo#>

SELECT ?country ?code ?olympiadName (COUNT(DISTINCT ?problem) AS ?ProblemCount)
WHERE {
  ?olympiad eliozo:olympiadName ?olympiadName ;
            eliozo:olympiadDescription ?olympiadDescription ;
            eliozo:olympiadCountry ?country ;
            eliozo:olympiadCode ?code .
  ?problem rdf:type eliozo:Problem ;
           eliozo:country ?country ;
           eliozo:olympiadCode ?code .
  FILTER (lang(?olympiadName) = "lv")
            FILTER (lang(?olympiadDescription) = "lv")
}
GROUP BY ?country ?code ?olympiadName"""
    return sparql_query(query)


def getSPARQLProblemSolvedCounts():
    query = """PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
    PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
    PREFIX eliozo: <http://www.dudajevagatve.lv/eliozo#>

    SELECT ?country ?code ?olympiadName (COUNT(DISTINCT ?problem) AS ?ProblemCount)
    WHERE {
    ?olympiad eliozo:olympiadName ?olympiadName ;
                eliozo:olympiadDescription ?olympiadDescription ;
                eliozo:olympiadCountry ?country ;
                eliozo:olympiadCode ?code .
    ?problem rdf:type eliozo:Problem ;
            eliozo:problemSolution ?soln ;
            eliozo:country ?country ;
            eliozo:olympiadCode ?code .
    FILTER (lang(?olympiadName) = "lv")
                FILTER (lang(?olympiadDescription) = "lv")
    }
    GROUP BY ?country ?code ?olympiadName"""
    return sparql_query(query)


# RDF class (and, for SKOS trees, the level) with the taxonomy of each metadata
# property. ``suggestedGrade`` has none: grades are plain numbers.
_TAXONOMY_PATTERNS = {
    'questionType': '?value a eliozo:Question .',
    'domain': '?value a eliozo:Domain . FILTER NOT EXISTS { ?value skos:broader ?parent }',
    'subdomain': '?value a eliozo:Domain ; skos:broader ?parent .',
    'topic': '?value a eliozo:Topic .',
    'method': '?value a eliozo:Method .',
    # Concept groups are only headings and are never assigned to problems
    'statementConcept': '?value a eliozo:Concept . FILTER NOT EXISTS { ?value eliozo:assignable false }',
    'olympiad': '?value a eliozo:Olympiad .',
}

_STATS_PREFIXES = """PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
PREFIX eliozo: <http://www.dudajevagatve.lv/eliozo#>
"""


def getSPARQLValueDistribution(prop):
    """Number of problems by collection and by how many values of ``prop`` they have.

    Covers every problem in the store; problems without the property have
    ``valueCount`` 0. ``country`` and ``code`` are unbound for textbook problems.
    """
    return sparql_query(_STATS_PREFIXES + f"""
SELECT ?country ?code ?olympiadType ?valueCount (COUNT(?problem) AS ?ProblemCount)
WHERE {{
  {{
    SELECT ?problem ?country ?code ?olympiadType (COUNT(DISTINCT ?value) AS ?valueCount)
    WHERE {{
      ?problem a eliozo:Problem .
      OPTIONAL {{ ?problem eliozo:country ?country }}
      OPTIONAL {{ ?problem eliozo:olympiadCode ?code }}
      OPTIONAL {{ ?problem eliozo:olympiadType ?olympiadType }}
      OPTIONAL {{ ?problem eliozo:{prop} ?value }}
    }}
    GROUP BY ?problem ?country ?code ?olympiadType
  }}
}}
GROUP BY ?country ?code ?olympiadType ?valueCount""")


def getSPARQLUsedValues(prop):
    """Distinct values of ``prop`` over all problems (IRIs or literals)."""
    return sparql_query(_STATS_PREFIXES + f"""
SELECT DISTINCT ?value WHERE {{ ?problem a eliozo:Problem ; eliozo:{prop} ?value . }}""")


def getSPARQLTaxonomyValues(prop):
    """IRIs of all values the taxonomy offers for ``prop`` (a key of _TAXONOMY_PATTERNS)."""
    return sparql_query(_STATS_PREFIXES + f"""
SELECT DISTINCT ?value WHERE {{ {_TAXONOMY_PATTERNS[prop]} }}""")
