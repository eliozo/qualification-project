# Concepts

A **concept** is a mathematical notion from a problem statement or
a specific solution such as `prime number`, `square root`, `triangle`, `parity`.
Concepts help to find problems by their vocabulary and to see which terms a student
must know. See also the [ontology overview](/ontology).
There is **one list of concepts** used both for problem statements and solutions.

| | |
|---|---|
| Class | `eliozo:Concept` |
| Problem property | `eliozo:statementConcept`, value is a concept node, e.g. `eliozo:TRM_PrimeNumbers` |
| Solution property | `eliozo:solutionConcept`, value is a concept node from the same list |
| Size | 224 concepts in 30 groups |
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

### Which concepts to assign

A concept is a **statement concept** if a reader needs the term to understand what is
given and what is asked. Decide this from the statement alone, before solving. It is a
**solution concept** if this solution names the term or its argument relies on it. Decide
this for every solution separately.

* Assign the most precise concept: `TRM_QuadraticEquation` rather than
  `TRM_EquationConcept`. Use general concepts such as `TRM_EquationConcept` only when no
  more precise one fits.
* Do not assign concepts that are mentioned only in passing. For example,
  `TRM_ArithmeticOperations` fits a problem about the operations themselves (their order,
  brackets, signs or possible results), not every problem with a calculation.
* Do not add to the statement a concept that you noticed only while solving, even if every
  solution uses it.

Some terms are recognised by the wording, although the term itself is not written there:

| The text says | Concept | Assign to |
|---|---|---|
| "solve in integers", "find all integers $x$, $y$" | `TRM_DiophantineEquation` | statement |
| letters stand for digits | `TRM_Cryptarithm` | statement |
| "a ten-digit number" | `TRM_DigitCount` | statement |
| "for which values of a does the equation ..." | `TRM_ParameterConcept` | statement |
| "find the largest value" | `TRM_MaxMinValue` | statement |
| "no three points lie on one line" | `TRM_GeneralPosition` | statement |
| "who wins, regardless of the opponent's moves" | `TRM_StrategyConcept` | statement |
| cities and roads, people who know each other | `TRM_GraphConcept` | solution, if it uses a graph |
| everyone has played everyone once | `TRM_TournamentGraph` | solution, if it uses a graph |

Ways of proving are not concepts. An invariant, the pigeonhole principle, induction or
proof by contradiction is a [method](/content/ontology_methods) of the solution
(`MTH_Invariant`, `MTH_Pigeonhole` etc.), and a theorem that is applied, such as the
Pythagorean theorem, is a [topic](/content/ontology_topics). "An example and a proof that
nothing better is possible" is expressed by the
[question type](/content/ontology_question_types) `QTY_FindOptimal`.

The wording is only a hint: "find the largest value" does not mean that the solution uses
`TRM_UpperLowerBound`; look at the solution itself.

### Patterns for queries

Here `?p` is a problem and `?c` is a concept. To look for one particular concept, write
its node, such as `eliozo:TRM_EvenOddParity`, in place of `?c`.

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
| `eliozo:descEN`, `eliozo:descLV`, `eliozo:descLT` | definition in the three languages, may contain formulas; for a group, its scope note for editors | |
| `eliozo:conceptNumber` | position in the list: the group and the place in it | `"2.2"` |
| `eliozo:sorter_L1`, `eliozo:sorter_L2` | the same position as integers; `eliozo:sorter_L2` is 0 for a group | `2`, `2` |
| `skos:broader` / `skos:narrower` | the group / its concepts | `eliozo:TRM_DivisibilityStructures` |
| `eliozo:assignable` | `false` for groups; concepts do not have this property | `false` |
| `eliozo:conceptDomain` | where the concept is usually taught: `Alg`, `Comb`, `Geom` or `NT` | `"NT"` |
| `skos:related` | related concepts, in both directions | `eliozo:TRM_CompositeNumbers` |
| `eliozo:typicalTopic` | typical [topics](/content/ontology_topics) | `eliozo:Primes` |
| `eliozo:typicalMethod` | typical [methods](/content/ontology_methods) | `eliozo:MTH_ModularParity` |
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
  `TRM_GCD` is in the group `TRM_DivisibilityStructures`.
* Concepts that are close in meaning, also from different groups, are linked by
  `skos:related`.

### Placing a concept in a group

The description of a group (`eliozo:descEN` etc.) is a **scope note** for editors of the
metadata: what to include in the group, what to exclude and which group the excluded
concepts belong to. Visitors see only the title of the group on the [concepts](/concepts)
page, so the title must be clear without the note.

* Choose the group by **what the term means**, not by the problems in which it is used.
  Parity is in `TRM_DivisibilityStructures`, even if it is mostly used in invariants.
* A concept belongs to exactly one group. If two groups fit, follow their scope notes and
  link the concept with related ones by `skos:related` (column `SeeAlso`).
* A general notion and its special cases may be in different groups: `TRM_Triangle` is in
  `TRM_GeometryBasics`, but `TRM_SpecialTriangles` is in `TRM_GeometryShapes`;
  `TRM_Coloring` is in `TRM_DiscreteStructures`, but `TRM_GraphColoringConcept` is in
  `TRM_Graphs`.
* When a new concept changes the limits of a group, update the scope note in all three
  languages.

### Writing a description

The list of concepts is a small dictionary. A description defines the term; it may add a
basic property, a formula or a short example. Do not write why the term is useful, how
often it occurs in olympiads or in which grade it is taught. The Latvian text is the
source for the English and Lithuanian ones.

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
* A concept in a *solution* says more: a solution with `TRM_EvenOddParity` often uses
  `MTH_ModularParity`. The method itself is a separate property of the solution.

To find problems by topic, method or genre, use the properties of the problem itself:
`eliozo:topic`, `eliozo:method` and `eliozo:subdomain`.

## Examples

Problems that use both divisibility and prime numbers, in the statement or in a solution: [open the query](/advanced_search?queryLabel=onto-concept-divisibility-primes).

Problems grouped by the concepts of their statements, with the Latvian term as subtitle: [open the query](/advanced_search?queryLabel=onto-concept-by-term).

Problems with a solution that uses parity: [open the query](/advanced_search?queryLabel=onto-concept-parity-in-solution).

Related: [models](/content/ontology_models) refer to the concepts they are built
from.
