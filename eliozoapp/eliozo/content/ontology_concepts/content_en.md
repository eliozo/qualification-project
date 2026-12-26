# Concepts

A **concept** is a mathematical notion from a problem statement or
a specific solution such as `prime number`, `square root`, `triangle`, `invariant`.
Concepts help to find problems by their vocabulary and to see which terms a student
must know. See also the [ontology overview](/ontology).
There is **one list of concepts** used both for problem statements and solutions. 

| | |
|---|---|
| Class | `eliozo:Concept` |
| Problem property | `eliozo:concept`, value is a concept node, e.g. `eliozo:TRM-divisibility` |
| In the store now | 134 older concepts, no hierarchy; node names start with `TRM-` |
| Prepared | 286 rows: 30 groups and 256 concepts, not yet in the store; node names start with `TRM_` |
| Browse | [Order > by Concept](/concepts) |

**Status.** The sections "In the store now" and "Examples" describe what can be
queried today. Everything else describes the prepared list and the proposed
properties, which cannot be used in queries yet.

## In the store now

| Property of a concept | Value | Example |
|---|---|---|
| `eliozo:conceptID` | ID, tagged `@en` | `"absolute-value"@en` |
| `eliozo:termEN` | English term | `"absolute value"@en` |
| `eliozo:termLV` | Latvian term | `"absolūtā vērtība"@lv` |
| `eliozo:descLV` | Latvian explanation (only some concepts) | |

Because `eliozo:conceptID` has a language tag, compare it with `"primes"@en` or with
`STR(?id) = "primes"`.

Two properties of a problem refer to concepts:

* `eliozo:concepts` — assigned by people, over 200 problems. It does not say whether
  the concept comes from the statement or from a solution.
* `eliozo:_hasSolutionConcept` — suggested by a language model, about 1200 problems,
  plain text with names from an earlier version of the prepared list. In spite of its
  name it **mixes both layers**: the model was asked for concepts that occur in the
  problem *or* are needed to solve it.

## The spreadsheet

The prepared list is the file `skos-concepts.csv`. It is meant to replace the "concepts"
tab of the Eliozo metadata spreadsheet, which still has the previous columns. Each row is
one group or one concept.

| Column | Meaning | Example |
|---|---|---|
| `L1`, `L2` | position in the list; `L2` = 0 marks a group | `2`, `2` |
| `Label` | unique ID: the prefix `TRM_` and a CamelCase name; never reused or renamed | `TRM_PrimeNumbers` |
| `TitleLv`, `TitleEn`, `TitleLt` | the term in Latvian, English and Lithuanian | `Pirmskaitļi`, `Prime numbers`, `Pirminiai skaičiai` |
| `DescriptionLv`, `DescriptionEn`, `DescriptionLt` | explanation in the three languages, may contain formulas | |
| `Domain` | `Alg`, `Comb`, `Geom`, `NT` or empty: where the concept is usually taught | `NT` |
| `TopicRefs` | one or a few typical [topics](/content/ontology_topics) | `Primes` |
| `MethodRefs` | one or a few typical [methods](/content/ontology_methods) | `MTH_InvariantMethod` |
| `GenreRefs` | one or a few typical [genres](/content/ontology_genres) | `DOM_PrimeFactors` |
| `SeeAlso` | one or a few related concepts from this list | `TRM_CompositeNumbers` |
| `LegacyIDs` | older concept IDs and labels that this concept replaces | `prime;primes` |
| `Notes` | remarks for editors; ignored when RDF is created | |

Rules for filling it in:

* The prefix is always `TRM_` with an underscore, also in `SeeAlso`. The hyphen
  (`TRM-`) is used only by the older concepts that are in the store now.
* `Label`, the three titles and `L1`, `L2` are required. Any other column may be empty.
* Several values in one cell are separated by `;`.
* A new concept goes to the end of its group, so that the numbers of other concepts do
  not change.
* An older ID appears under the concept that replaces it. An ID that was split
  (`ParityInvariant`) appears under both `TRM_EvenOddParity` and `TRM_Invariant`.

There are no columns for the name of the group and for grades. The group is the row with
the same `L1` and `L2` = 0; for grades see "Grades" below. References to hint types and
question types, which used to be in `SeeAlso`, are kept only as text in `Notes`.

### Hierarchy

The two levels are worth keeping, because 256 terms are too many for one flat list and
because a query can then ask for a whole group ("any concept about graphs"). However,
the hierarchy is only thematic:

* There are exactly two levels. A third one is not needed; finer theory belongs to
  topics.
* Groups are only headings. Problems and solutions are labelled with concepts, never
  with groups.
* `skos:broader` means "belongs to this group", not "is a kind of". For example,
  `TRM_EuclideanAlgorithm` is in the group `TRM_DivisibilityStructures`.
* Relations between two concepts, also from different groups, go to `SeeAlso`.

### Domain

The domain of a concept must not be used to guess the domain of a problem. Geometric
concepts do occur almost only in geometry problems, but algebraic ones are found in
problems of all four domains, and logical ones (`TRM_ProofByContradiction`,
`TRM_ExistenceVsUniversal`) have no domain of their own. To find, for example, geometry
problems that use parity, combine the concept with the domain **of the problem**
(`eliozo:domain "Geom"`).

### Grades

A concept has no grade of its own: it depends on the country, the curriculum and the
year. A curriculum should point to concepts, not the other way round. A
curriculum entry can also say when the concept is first taught and tested, and "which
problems can grade 7 solve in February" becomes a query over the curriculum. A concept
that no curriculum points to is outside the school curriculum.

## Links to topics, methods and genres

A concept is a *word that is used*, a topic is *theory that is applied*. A problem may
mention a triangle and be solved by counting. References from concepts to other
classifiers are therefore of three strengths:

| Strength | Links | How to use them |
|---|---|---|
| By definition | concept → its group | always holds; follow `skos:broader` in queries |
| Expected from the meaning, but only if the concept is used **in a solution** | `TRM_Invariant` → `MTH_InvariantMethod`, `TRM_PigeonholePrinciple` → `MTH_PigeonholePrincipleBasic`, `TRM_MathematicalInduction` → `MTH_MathematicalInduction`, `TRM_ProofByContradiction` → `MTH_ContradictionMethod` | propose the method to an editor |
| Typical | all other `TopicRefs`, `MethodRefs`, `GenreRefs` | rank suggestions, show "see also" links |

A concept in a *statement* implies no topic and no method. It may hint at a genre,
which is also visible before solving.

How often the links hold was checked on the problems that have both suggested concepts
and a topic, method or genre in the metadata (concepts found in at least 5 such problems):

| Link | How often it holds | Strong | Weak |
|---|---|---|---|
| concept → topic in `TopicRefs`, or a topic below it | 28% (6% by chance) | `TRM_DivisibilityRules` 90%, `TRM_Triangle` 75% | `TRM_EvenOddParity` 21%, `TRM_DivisibilityRelation` 7% |
| concept → method | 64% | `TRM_Invariant` 95%, `TRM_PigeonholePrinciple` 82% | `TRM_EvenOddParity` 29%, `TRM_ProofByContradiction` 0 of 7 |
| concept → genre | 33% | `TRM_MagicConfiguration` 100%, `TRM_LatticeGrid` 77% | `TRM_PrimeNumbers` 13% |

The numbers are only indicative: the samples are small (286 problems for topics), the
concepts were not reviewed and many topics and methods may be missing (this may explain
`TRM_ProofByContradiction`; `TRM_MathematicalInduction` could not be checked at all). Still, they show that the
links are useful as suggestions and too weak to assign metadata automatically. **A
topic, method or genre must never be added to a problem only because of a concept.**

The same name does not make a link stronger: 27 names occur in both lists, for example
the concept `TRM_Triangle` and the topic `Triangle`, and they remain two different nodes.

## Proposed RDF properties

### Using a concept

| Property | Subject | Meaning |
|---|---|---|
| `eliozo:statementConcept` | `eliozo:Problem` | the concept is named in the statement, or is needed to understand it |
| `eliozo:solutionConcept` | `eliozo:Solution` | this particular solution uses the concept |
| `eliozo:concepts` | `eliozo:Problem` | the problem uses the concept in some way: the union of the two, and older labels whose layer is not known |

Rules for labelling:

* Every solution has its own `eliozo:solutionConcept` values, because two solutions of
  one problem often use different concepts.
* A concept that is in the statement and is also essential in the solution gets both
  properties.
* Hidden structure belongs to the solution. If the statement speaks about cities and
  flights, `TRM_GraphConcept` is a solution concept; if it says "graph", it is a statement
  concept as well.
* The store does not infer triples, so the program that creates the RDF data has to
  write `eliozo:concepts` for every concept of the statement and of all solutions.
  Existing queries and the page [by Concept](/concepts) then continue to work.
* A problem file marks the solution by its number: 1 is the first solution
  (`## Solution-1`, `## Atrisinājums-1`), the same number as `eliozo:solutionNum`.
* Labels suggested by a model use the same two properties. The labels that replaced
  `eliozo:_hasSolutionConcept` have not been reviewed one by one, so some of them are
  words of the statement that the solution does not need.

Example:

    eliozo:LV.AMO.2030.9.2 a eliozo:Problem ;
        eliozo:statementConcept eliozo:TRM_PositiveIntegers ;
        eliozo:concepts eliozo:TRM_PositiveIntegers, eliozo:TRM_EvenOddParity ;
        eliozo:problemSolution eliozo:SOLN.LV.AMO.2030.9.2.SUB1 .

    eliozo:SOLN.LV.AMO.2030.9.2.SUB1 a eliozo:Solution ;
        eliozo:solutionConcept eliozo:TRM_EvenOddParity .

What can be asked:

| Question | Pattern |
|---|---|
| the statement mentions the concept | `?p eliozo:statementConcept ?c` |
| some solution uses it | `?p eliozo:problemSolution/eliozo:solutionConcept ?c` |
| only a solution uses it | the previous pattern with `FILTER NOT EXISTS { ?p eliozo:statementConcept ?c }` |
| it is used anywhere | `?p eliozo:concepts ?c` |
| any concept of a group | `?p eliozo:concepts/skos:broader eliozo:TRM_Graphs` |

"Only a solution uses it" is reliable only for problems whose statement concepts have
been labelled.

### Describing a concept

| Property | From column | Value |
|---|---|---|
| `eliozo:conceptID` | `Label` | text, tagged `@en` as now |
| `eliozo:termLV`, `eliozo:termEN`, `eliozo:termLT` | `TitleLv`, `TitleEn`, `TitleLt` | text with a language tag |
| `eliozo:descLV`, `eliozo:descEN`, `eliozo:descLT` | `DescriptionLv`, `DescriptionEn`, `DescriptionLt` | text with a language tag |
| `eliozo:conceptNumber`, `eliozo:sorter_L1`, `eliozo:sorter_L2` | `L1`, `L2` | `"2.2"`, `2`, `2` |
| `skos:broader`, `skos:narrower` | `L1`, `L2` | the group / its concepts |
| `eliozo:assignable` | `L2` = 0 | `false`, only for groups |
| `eliozo:conceptDomain` | `Domain` | text, e.g. `"NT"` |
| `skos:related` | `SeeAlso` | another concept, in both directions |
| `eliozo:typicalTopic` | `TopicRefs` | a topic node |
| `eliozo:typicalMethod` | `MethodRefs` | a method node |
| `eliozo:typicalGenre` | `GenreRefs` | a genre node |
| `dcterms:isReplacedBy` | `LegacyIDs` | written on the *older* concept, points to the new one; only for the older hyphenated IDs, since the CamelCase names were never nodes |

`Notes` is not exported.

The node name is `eliozo:` followed by the `Label`, which already contains the prefix.
The prefix is necessary, since topics have no prefix: `eliozo:Triangle` is the topic and
`eliozo:TRM_Triangle` is the concept.

    eliozo:TRM_PrimeNumbers a eliozo:Concept ;
        eliozo:conceptID "TRM_PrimeNumbers"@en ;
        eliozo:termEN "Prime numbers"@en ;
        eliozo:termLV "Pirmskaitļi"@lv ;
        eliozo:termLT "Pirminiai skaičiai"@lt ;
        eliozo:conceptNumber "2.2" ;
        eliozo:sorter_L1 2 ;
        eliozo:sorter_L2 2 ;
        eliozo:conceptDomain "NT" ;
        skos:broader eliozo:TRM_DivisibilityStructures ;
        skos:related eliozo:TRM_CompositeNumbers ;
        eliozo:typicalTopic eliozo:Primes ;
        eliozo:typicalGenre eliozo:DOM_PrimeFactors .

    eliozo:TRM-primes dcterms:isReplacedBy eliozo:TRM_PrimeNumbers .

    eliozo:LV.AVG.2025.7A a eliozo:Curriculum ;
        eliozo:introducesConcept eliozo:TRM_PointLineSegmentRay .

The last statement shows the direction of the link from a curriculum; the names of the
curriculum class and properties are only an example.

## Before the prepared list is used

* **The programs have to be changed first.** The import still reads the older property
  names and writes node names with `TRM-`. If the problem files are imported before that,
  the page [by Concept](/concepts) becomes empty.
* **Older labels are mapped** in `LegacyIDs`. Only `remove` has no counterpart and was
  dropped. Some older concepts are duplicates (`prime` and `primes`, `coprimes` and
  `mutual-primes`), others are merged (`graph`, `vertex` and `edge` are now
  `TRM_GraphConcept`).
* **One older ID can have several meanings.** `LegacyIDs` gives the usual one: `square`
  is replaced by `TRM_SquareFigure`, but in some problems it meant a square of a number
  (`TRM_PerfectSquares`). In the problem files such labels of
  statements were converted by reading the statement.
* **Translations need a review.** `TitleLt`, `DescriptionEn` and `DescriptionLt` were
  written by a language model.

## Examples

Problems that use both divisibility and prime numbers: [open the query](/advanced_search?queryLabel=onto-concept-divisibility-primes).

Problems grouped by their concepts, with the Latvian term as subtitle: [open the query](/advanced_search?queryLabel=onto-concept-by-term).

Problems whose machine-suggested concepts include "Invariant": [open the query](/advanced_search?queryLabel=onto-concept-suggested-invariant).

Related: [models](/content/ontology_models) refer to the concepts they are built
from.
