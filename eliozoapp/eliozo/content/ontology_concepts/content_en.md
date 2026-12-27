# Concepts

A **concept** is a mathematical notion from a problem statement or
a specific solution such as `prime number`, `square root`, `triangle`, `invariant`.
Concepts help to find problems by their vocabulary and to see which terms a student
must know. See also the [ontology overview](/ontology).
There is **one list of concepts** used both for problem statements and solutions.

| | |
|---|---|
| Class | `eliozo:Concept` |
| Problem property | `eliozo:statementConcept`, value is a concept node, e.g. `eliozo:TRM_PrimeNumbers` |
| Solution property | `eliozo:solutionConcept`, value is a concept node from the same list |
| Size | 256 concepts in 30 groups |
| Browse | [Order > by Concept](/concepts): all concepts and the problems that have them in the statement; tick "Terms in solutions too" to see (in smaller print) also the solutions that use them |

## Concepts of problems and solutions

| Property | Subject | Meaning |
|---|---|---|
| `eliozo:statementConcept` | `eliozo:Problem` | the concept is named in the statement, or is needed to understand it |
| `eliozo:solutionConcept` | `eliozo:Solution` | this particular solution uses the concept |

A problem or a solution can have several concepts; each one is a separate value of the
property.

* **Solutions are described separately**, because two solutions of one problem often use
  different concepts. A problem is linked to its solutions by `eliozo:problemSolution`.
* **A concept can be in both places.** If it is in the statement and is also essential in
  a solution, the problem and the solution both have it.
* **Hidden structure belongs to the solution.** If the statement speaks about cities and
  flights, `TRM_GraphConcept` is a concept of the solution; if it says "graph", it is a
  concept of the statement as well.

For example, in the problem
[LV.AMO.2012.8.4](/problem?problemid=LV.AMO.2012.8.4) eleven integers are written around
a circle, and the sum of any three consecutive ones is divisible by 5. The sum and
divisibility are in the statement; congruences appear only in the solutions:

    eliozo:LV.AMO.2012.8.4 a eliozo:Problem ;
        eliozo:statementConcept eliozo:TRM_SumConcept, eliozo:TRM_DivisibilityRelation ;
        eliozo:problemSolution eliozo:SOLN.LV.AMO.2012.8.4.SUB1,
                               eliozo:SOLN.LV.AMO.2012.8.4.SUB2 .

    eliozo:SOLN.LV.AMO.2012.8.4.SUB1 a eliozo:Solution ;
        eliozo:solutionConcept eliozo:TRM_DivisibilityRelation,
                               eliozo:TRM_ModularArithmetic, eliozo:TRM_WholeIntegers .

    eliozo:SOLN.LV.AMO.2012.8.4.SUB2 a eliozo:Solution ;
        eliozo:solutionConcept eliozo:TRM_DivisibilityRelation,
                               eliozo:TRM_ModularArithmetic .

### Patterns for queries

Here `?p` is a problem and `?c` is a concept. To look for one particular concept, write
its node, such as `eliozo:TRM_Invariant`, in place of `?c`.

| Question | Pattern |
|---|---|
| the statement mentions the concept | `?p eliozo:statementConcept ?c` |
| some solution uses it | `?p eliozo:problemSolution/eliozo:solutionConcept ?c` |
| only a solution uses it | the previous pattern with `FILTER NOT EXISTS { ?p eliozo:statementConcept ?c }` |
| the statement mentions any concept of a group | `?p eliozo:statementConcept/skos:broader eliozo:TRM_Graphs` |

To find the concept anywhere, in the statement or in some solution, join the two paths
with `|`:

    ?p eliozo:statementConcept|(eliozo:problemSolution/eliozo:solutionConcept) ?c .

A problem can match in several ways, for example by two of its solutions; use
`SELECT DISTINCT` to list it once.

**The labels are not complete.** Over 200 problems have statement concepts and about 1200
problems have solution concepts. A missing concept therefore does not prove that the
concept is not used, and "only a solution uses it" is reliable only for problems that
have some statement concepts. Most of the solution concepts were suggested by a language
model and have not been reviewed one by one.

## Properties of a concept

| Property | Value | Example |
|---|---|---|
| `eliozo:conceptID` | ID, the same as the node name, tagged `@en` | `"TRM_PrimeNumbers"@en` |
| `eliozo:termEN`, `eliozo:termLV`, `eliozo:termLT` | the term in English, Latvian and Lithuanian | `"Prime numbers"@en`, `"Pirmskaitļi"@lv`, `"Pirminiai skaičiai"@lt` |
| `eliozo:descEN`, `eliozo:descLV`, `eliozo:descLT` | explanation in the three languages, may contain formulas | |
| `eliozo:conceptNumber` | position in the list: the group and the place in it | `"2.2"` |
| `eliozo:sorter_L1`, `eliozo:sorter_L2` | the same position as integers; `eliozo:sorter_L2` is 0 for a group | `2`, `2` |
| `skos:broader` / `skos:narrower` | the group / its concepts | `eliozo:TRM_DivisibilityStructures` |
| `eliozo:assignable` | `false` for groups; concepts do not have this property | `false` |
| `eliozo:conceptDomain` | where the concept is usually taught: `Alg`, `Comb`, `Geom` or `NT` | `"NT"` |
| `skos:related` | related concepts, in both directions | `eliozo:TRM_CompositeNumbers` |
| `eliozo:typicalTopic` | typical [topics](/content/ontology_topics) | `eliozo:Primes` |
| `eliozo:typicalMethod` | typical [methods](/content/ontology_methods) | `eliozo:MTH_InvariantMethod` |
| `eliozo:typicalGenre` | typical [genres](/content/ontology_genres) | `eliozo:DOM_PrimeFactors` |

Because `eliozo:conceptID` has a language tag, compare it with `"TRM_PrimeNumbers"@en` or
with `STR(?id) = "TRM_PrimeNumbers"`.

All names of concepts start with `TRM_`. The prefix distinguishes them from topics, which
have no prefix: `eliozo:Triangle` is the topic and `eliozo:TRM_Triangle` is the concept.

### Groups

Every concept belongs to one thematic group, such as `TRM_DivisibilityStructures` or
`TRM_Graphs`. There are exactly two levels.

* Groups are only headings. Problems and solutions are labelled with concepts, never
  with groups; to find everything in a group, follow `skos:broader`.
* `skos:broader` means "belongs to this group", not "is a kind of". For example,
  `TRM_EuclideanAlgorithm` is in the group `TRM_DivisibilityStructures`.
* Concepts that are close in meaning, also from different groups, are linked by
  `skos:related`.

### Domain

The domain of a concept does not tell the domain of a problem. Geometric concepts do
occur almost only in geometry problems, but algebraic and logical ones are found in
problems of all four domains. To find, for example, geometry problems that use parity,
combine the concept with the domain **of the problem** (`eliozo:domain "Geom"`).

## Links to topics, methods and genres

A concept is a *word that is used*, a topic is *theory that is applied*. A problem may
mention a triangle and be solved by counting. Therefore `eliozo:typicalTopic`,
`eliozo:typicalMethod` and `eliozo:typicalGenre` are only suggestions of where to look
next: a problem with the concept does not have to have that topic, method or genre.

* A concept in a *statement* implies no topic and no method. It may hint at a genre,
  which is also visible before solving.
* A concept in a *solution* says more, especially if it names an idea of proof:
  a solution with `TRM_Invariant` usually uses `MTH_InvariantMethod`.

To find problems by topic, method or genre, use the properties of the problem itself:
`eliozo:topic`, `eliozo:method` and `eliozo:subdomain`.

## Examples

Problems that use both divisibility and prime numbers, in the statement or in a solution: [open the query](/advanced_search?queryLabel=onto-concept-divisibility-primes).

Problems grouped by the concepts of their statements, with the Latvian term as subtitle: [open the query](/advanced_search?queryLabel=onto-concept-by-term).

Problems with a solution that uses an invariant: [open the query](/advanced_search?queryLabel=onto-concept-suggested-invariant).

Related: [models](/content/ontology_models) refer to the concepts they are built
from.
