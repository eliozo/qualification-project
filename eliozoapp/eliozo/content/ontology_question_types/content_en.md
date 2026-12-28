# Question types

The **question type** tells what kind of answer the problem asks for, and so what parts a
complete solution must have: "find all" needs the solutions *and* a proof that there are no
others; "find the largest" needs an example *and* a bound. The question type is determined
by these **required parts**, not by the words of the statement or the exact order of
quantifiers. See also the [ontology overview](/ontology).

The form in which the answer is handed in (a full solution, only a number, a choice from
several options) is not a question type; it is described by the
[response type](/content/ontology_response_types).

| | |
|---|---|
| Class | `eliozo:Question` |
| Problem property | `eliozo:questionType`, value is the ID as **text**, e.g. `"QTY_FindAll"` |
| Size | 14 question types on two levels (4 groups, 10 subtypes) |
| Vocabulary | `skos-questionTypes.csv` |
| Browse | [Filters](/filter) (by question type) |

## The question types

Every type has a formal name, one canonical question and a list of other typical wordings
(the properties `eliozo:questionCanonical` and `eliozo:questionOtherForms`).

| ID | Parent | Name | Canonical question | Required parts of the solution |
|---|---|---|---|---|
| `QTY_Find` | | Find | Find … | depends on the subtype |
| `QTY_FindAll` | `QTY_Find` | Find All Solutions | Find all … | all answers; a check that each of them satisfies the conditions; a proof that there are no other answers |
| `QTY_FindValue` | `QTY_Find` | Find a Value or a Count | Compute … | the value or the count; a computation or a count with justification (when counting, without omissions and repetitions) |
| `QTY_FindOptimal` | `QTY_Find` | Find the Optimum | Find the largest (smallest) … | the optimal value; an example that attains it; a bound showing that no better value is possible |
| `QTY_Construct` | | Construct | Show … | depends on the subtype |
| `QTY_ConstructExample` | `QTY_Construct` | Construct an Example | Give an example of … | the example; a check that it satisfies all the conditions |
| `QTY_ConstructProcedure` | `QTY_Construct` | Construct a Procedure | Show how … | the procedure step by step; a proof that it achieves the result in every admissible case |
| `QTY_Prove` | | Prove | Prove that … | depends on the subtype |
| `QTY_ProveExistence` | `QTY_Prove` | Prove Existence | Prove that there exists … | an object or a construction with a check, or a non-constructive argument that the object exists |
| `QTY_ProveUniversal` | `QTY_Prove` | Prove a Universal Statement | Prove that for all … | a general argument that covers all cases (or a complete enumeration of a finite set of cases) |
| `QTY_Decide` | | Decide | Is it true that …? | depends on the subtype |
| `QTY_DecideExistence` | `QTY_Decide` | Decide Existence | Is it possible to …? | the answer yes or no; if yes, one example with a check; if no, a general proof of impossibility |
| `QTY_DecideUniversal` | `QTY_Decide` | Decide a Universal Statement | Is it always true that …? | the answer yes or no; if yes, a general proof; if no, one counterexample with a check |
| `QTY_DecideWinner` | `QTY_Decide` | Decide the Winner | Who wins with correct play? | the winner (or a draw); the winner's strategy; a proof that the strategy answers every move of the opponent |

A question type node has the following properties; the texts are in Latvian and English.

| Property | Value |
|---|---|
| `eliozo:questionID`, `skos:prefLabel` | the ID, e.g. `"QTY_FindAll"` |
| `eliozo:questionName` | the name |
| `eliozo:questionCanonical` | the canonical question |
| `eliozo:questionOtherForms` | other typical wordings (subtypes and some of the groups) |
| `eliozo:questionRequiredParts` | the required parts of the solution |
| `eliozo:questionDescription` | description: when to use the type |
| `eliozo:questionNumber`, `eliozo:sorter_L1`, `eliozo:sorter_L2` | the number (`"1.1"`) and the sort keys |
| `skos:broader`, `skos:narrower` | the group and its subtypes |
| `skos:related` | related types |

## How to choose the type

The words of the statement do not determine the type uniquely: "Find …" can be the beginning
of four different types. The type is chosen by the following questions.

1. **Is the truth of the statement given?** If it is given and a proof has to be written, the
   group is `QTY_Prove`; if it has to be found out, the group is `QTY_Decide`.
2. **Would one concrete example settle the question?** If yes, the type is an existence type
   (`QTY_ProveExistence`, `QTY_DecideExistence`); if no, a universal type
   (`QTY_ProveUniversal`, `QTY_DecideUniversal`). This test replaces the counting of
   quantifiers. For example, "prove that for every $n$ there exists …" is a universal
   statement, because an example for one $n$ does not settle it; impossibility statements
   ("prove that it is impossible to …") are universal too. If the first quantifier ranges
   over a very small set that can be checked case by case, the type is determined by the next
   requirement.
3. **Is the unknown defined by a condition?** If the unknown is defined by an equation or a
   property, the type is `QTY_FindAll` (it has to be proved that there are no other answers).
   If the statement itself determines one object (a determined configuration, a given
   expression, a number of objects), the type is `QTY_FindValue`. In case of doubt,
   `QTY_FindAll` is chosen. A geometry problem that looks like `QTY_FindValue` but admits two
   configurations with different answers is annotated as `QTY_FindAll`.
4. **Must the object be exhibited?** If the answer is the example or the procedure itself, the
   group is `QTY_Construct`, and non-constructive arguments are not acceptable. If it only has
   to be proved that the object exists, the type is `QTY_ProveExistence`, and the pigeonhole
   principle, a proof by contradiction or strategy stealing are valid too.

The parent types (`QTY_Find`, `QTY_Construct`, `QTY_Prove`, `QTY_Decide`) are annotated only
if no subtype fits.

## What gets a type

- The type is given to a **question**. Most problems have one question, and the type applies
  to the whole problem.
- If a problem has parts (A), (B), every part has its own type.
- The type does not depend on the solution: it is the same for all valid solutions, and it can
  be given before a solution is known.
- In the group `QTY_Decide`, the answer (yes or no) only affects which parts the solution
  needs; the type itself does not depend on the answer.
- Lemmas and intermediate results inside a solution do not get a question type.

## Combined types

A question normally has **one** type. In exceptional cases, when one question needs the
required parts of two types, a second type is added. More than two types are not used. The
main type is the one that determines the overall structure of the solution; it is written
first in the metadata:

    * questionType:QTY_FindOptimal,QTY_ConstructProcedure

In the RDF store both types are values of the same property `eliozo:questionType`, and their
order is not kept.

| Wording | Main type | Second type | Explanation |
|---|---|---|---|
| "What is the smallest number of weighings needed to find the counterfeit coin?" | `QTY_FindOptimal` | `QTY_ConstructProcedure` | The example that attains the optimum is a procedure; the bound shows that fewer steps are not enough. |
| "For which values of $n$ does the first player win?" | `QTY_FindAll` | `QTY_DecideWinner` | For every value of $n$ the winner has to be determined and their strategy shown. |
| "Prove that the sum does not exceed 5, and show that equality is possible." | `QTY_ProveUniversal` | `QTY_ConstructExample` | The bound is a general argument; the case of equality is shown by an example. |

A combined type is **not** needed in the following cases.

- The problem has separate parts (A), (B): each of them gets its own type.
- "For which $n$ can a square be cut into $n$ squares?" is an ordinary `QTY_FindAll`: the
  check that every answer works is a construction, and the proof that there are no others is
  an impossibility argument. Both parts already belong to `QTY_FindAll`.
- A problem asking "How many …?" is `QTY_FindValue`, even if the solution first finds all the
  objects and then counts them.

## Games

In problems about games the type depends on what is given and what has to be shown.

| Wording | Type | What has to be shown |
|---|---|---|
| "Who wins with correct play?" | `QTY_DecideWinner` | the winner, their strategy and a proof that it works |
| "Show how the first player can win." | `QTY_ConstructProcedure` | the strategy and a proof that it works |
| "Prove that the first player can win." | `QTY_ProveExistence` | a proof that a strategy exists is enough (strategy stealing is valid too) |
| "For which values of $n$ does the first player win?" | `QTY_FindAll` + `QTY_DecideWinner` | the winner and the strategy for every value of $n$ |

`QTY_DecideWinner` is a separate type, because its parts cannot be expressed by other types.
In `QTY_DecideExistence` the answer "yes" is justified by an example, but the answer "no" by a
general proof of impossibility. In `QTY_DecideWinner` **both** answers are justified by a
construction: the strategy of the player who wins. The general argument is in the check of the
strategy: it must provide a reply to **every** move of the opponent.

Typical mistakes in this type:

- one played game is described instead of a strategy;
- the strategy provides replies only to the "reasonable" moves of the opponent;
- the winner is named, but it is not justified that the move prescribed by the strategy is
  always possible.

## Question types of test problems

The question type does not depend on how the answer is handed in. A problem of the Kangaroo
contest may be `QTY_FindValue` with an answer chosen from several options; in an olympiad the
same problem would be `QTY_FindValue` with a full solution. Test problems therefore also get a
question type: it tells what would have to be justified if the problem were given with a full
solution. How to mark the form of the answer, the answer itself and its unit is described in
[Response types](/content/ontology_response_types).

## Examples

"Find all" problems in number theory: [open the query](/advanced_search?queryLabel=onto-qtype-find-all-nt).

Because the problem holds the ID as text, it is joined with the vocabulary through
`eliozo:questionID`, e.g. to group all problems of the `QTY_Find` group by type: [open the query](/advanced_search?queryLabel=onto-qtype-find-group).

Multiple-choice test problems that can be turned into "find the largest or smallest"
problems with a full solution: [open the query](/advanced_search?queryLabel=onto-qtype-find-optimal-choice).

Related: the question type is in the problem statement layer, next to
[genres](/content/ontology_genres) and [concepts](/content/ontology_concepts); it points to
typical [methods](/content/ontology_methods). The type `QTY_FindOptimal` corresponds to the
strategy tag `ExampleAndBound`, the type `QTY_DecideWinner` to the method
`MTH_ProcedureGameStrategy`.
