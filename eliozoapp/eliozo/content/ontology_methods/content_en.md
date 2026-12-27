# Methods

A **method** is the reasoning pattern of a solution: mathematical induction, the
pigeonhole principle, an invariant, proof by contradiction. Where a
[topic](/content/ontology_topics) says *what theory* is used, the method says *how the
argument is built*. See also the [ontology overview](/ontology).

| | |
|---|---|
| Class | `eliozo:Method` |
| Solution property | `eliozo:method`, value is a method node, e.g. `eliozo:MTH_Invariant` |
| Problem property | `eliozo:method`: the methods of all solutions of the problem |
| Size | 63 methods, including 12 groups, on two levels; IDs start with `MTH_` |
| Browse | [Order > by Method](/methods) |

## Properties of a method

| Property | Value | Example |
|---|---|---|
| `eliozo:methodID` | ID, the same as the node name | `"MTH_PigeonholeBasic"` |
| `eliozo:methodName` | name in Latvian | `"Vairāk objektu nekā vietu"` |
| `eliozo:methodDescription` | description in Latvian | |
| `eliozo:methodNumber` | position in the tree | `"2.1"` |
| `eliozo:sorter_L1`, `eliozo:sorter_L2` | the same position as integers | `2`, `1` |
| `skos:broader` / `skos:narrower` | parent / children | `eliozo:MTH_Pigeonhole` |

The twelve method groups:

| No. | ID | Name |
|---|---|---|
| 1 | `MTH_Induction` | mathematical induction |
| 2 | `MTH_Pigeonhole` | pigeonhole principle and averaging |
| 3 | `MTH_Extremal` | extremal element |
| 4 | `MTH_Invariant` | invariants and monovariants |
| 5 | `MTH_Contradiction` | proof by contradiction |
| 6 | `MTH_Interpretation` | change of representation (algebraic, graph, geometric, coding, ...) |
| 7 | `MTH_Symmetry` | symmetry |
| 8 | `MTH_Auxiliary` | auxiliary constructions (new elements, colouring, substitution) |
| 9 | `MTH_Procedure` | procedures and strategies (case search, games, bounds on the number of steps) |
| 10 | `MTH_Counting` | counting arguments (double counting, bijection, recurrence) |
| 11 | `MTH_Modular` | parity and remainders |
| 12 | `MTH_Continuity` | continuity and limits |

## Methods of solutions

A method belongs to a solution, because two solutions of one problem often use different
methods. In the metadata of a problem it is written with the number of the solution:

    * method:1:MTH_ContradictionNonexistence
    * method:2:MTH_ModularParity,MTH_AuxiliaryColoring

The solution gets its own methods, and the problem gets the methods of all its solutions.
Therefore problems can be searched by method directly (`?p eliozo:method ?m`), and the
path `?p eliozo:problemSolution ?s . ?s eliozo:method ?m` tells which solution uses it.

* Use the most precise method; use a group, such as `MTH_Procedure`, only when none of its
  methods fits. A solution can have several methods.
* An example together with a proof that nothing better is possible is not a method. It is
  the usual structure of a solution to a `QTY_FindOptimal`
  [question](/content/ontology_question_types).
* Transforming expressions is a [topic](/content/ontology_topics):
  `eliozo:AlgebraicTransformations`.

The machine-suggested property `eliozo:_hasReasoningMethod` (plain text,
see the [overview](/ontology)) uses its own, finer names.

## Examples

Invariant problems, grouped by the kind of invariant: [open the query](/advanced_search?queryLabel=onto-method-invariants).

Induction problems for grades 9 to 12, grouped by grade: [open the query](/advanced_search?queryLabel=onto-method-induction).

Related: [hint types](/content/ontology_hint_types) suggest methods; a
[model](/content/ontology_models) refers to the method usually applied to it.
