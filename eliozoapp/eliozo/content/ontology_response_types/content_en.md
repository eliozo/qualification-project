# Response types

The **response type** tells in what form the solver hands in the answer: as a number, as
a choice from several options, as a full written solution. It is independent of the
[question type](/content/ontology_question_types), which tells what has to be found or
proved: the same question can be asked in different formats. See also the
[ontology overview](/ontology).

| | |
|---|---|
| Class | `eliozo:ResponseType` |
| Problem property | `eliozo:responseFormat`, value is the ID as **text**, e.g. `"RSP_AnswerNumeric"` |
| Correct answer | `eliozo:answer`, text |
| Unit of the answer | `eliozo:answerUnit`, text |
| Size | 7 response types, a flat list |
| Vocabulary | `responseTypes.csv` |

The class of the vocabulary is called `ResponseType`, but in the metadata of a problem the
line is always `responseFormat:`, not `responseType:`.

## Three separate questions

| Question | Metadata | Example |
|---|---|---|
| In what form is the answer handed in? | `responseFormat` | `RSP_AnswerNumeric` |
| What is the correct answer? | `answer` | `30` |
| In what unit is it measured? | `answerUnit` | `cm^2` |

Each line answers only its own question: the unit is not written into the answer, and the
response type does not repeat what is visible from the answer. In the Markdown file of a
problem it looks like this (`EE.PK.2015TEST.7.7`):

    * answer:30
    * answerUnit:cm^2
    * questionType:QTY_FindValue
    * responseFormat:RSP_AnswerNumeric

## The response types

| ID | What is handed in | How to write `answer` |
|---|---|---|
| `RSP_SolutionFull` | a full written solution with justification | optional; the final answer, if there is one |
| `RSP_SolutionBrief` | the answer and one or a few sentences with the key idea | the answer, without the explanation |
| `RSP_AnswerNumeric` | one number | the number: `165`, `-3`, `1/5`, `6.4` |
| `RSP_AnswerOpen` | a short answer that is not one number | an expression, a word, several values |
| `RSP_AnswerChoice` | one of the offered options | the letter of the option: `C` |
| `RSP_AnswerMultiSelect` | all correct options among those offered | the letters or numbers of all correct options: `2;5`; options without a label are numbered in the order of the text |
| `RSP_AnswerYesNo` | one of two answers | `T` (yes, true) or `N` (no, false) |

If a problem has no `responseFormat`, `RSP_SolutionFull` is assumed. The label `RSP_Answer`
is not used, because it does not tell what kind of answer is expected.

A response type node has `eliozo:responseTypeID`, `eliozo:responseTypeName`,
`eliozo:responseTypeCanonical` (a typical instruction), `eliozo:responseTypeOtherForms`,
`eliozo:responseTypeRequiredParts`, `eliozo:responseTypeDescription` (texts in Latvian and
English), `eliozo:responseTypeNumber` and `eliozo:sorter_L1`.

## Numeric or open?

`RSP_AnswerNumeric` always means **exactly one number**: an integer, a fraction or a
decimal. Then one checking rule is enough for all such problems: compare the two values as
numbers. For example, `073` equals `73`, and `2/4` equals `1/2`.

| Answer | Response type | Reason |
|---|---|---|
| $408$ cm, the unit is given in the problem | `RSP_AnswerNumeric` + `answerUnit` | one number; the unit is shown next to the input field |
| $30$ % | `RSP_AnswerNumeric` + `answerUnit` | the percent sign is a unit, not a part of the number |
| a length, and the solver chooses the unit (mm or cm) | `RSP_AnswerOpen` | the unit is a part of the answer; no `answerUnit` |
| $2.4\pi$ cm, $\sqrt{2}$ | `RSP_AnswerOpen` | an expression; the unit can still be in `answerUnit` |
| $12$ and $18$ | `RSP_AnswerOpen` | several values |
| coordinates, a time of day, a sequence of letters | `RSP_AnswerOpen` | not one number |

## How to write `answer` and `answerUnit`

* Write a number plainly, without <code>&#36;</code> signs, units or words: `6.4`, not "6.4 cm".
* Use a decimal **point**. A comma separates several values in the metadata, so `6,4`
  would become two answers.
* For the same reason, separate several values by a semicolon: `1;2`.
* `answerUnit` is what the solver sees after the input field, e.g. `cm`, `cm^2`, `°`, `%`,
  `€`, `min`. Use it only if the unit follows from the problem statement.
* All values share the one unit: `answer:1;2` with `answerUnit:kg` means 1 kg and 2 kg.
* Take the answer from the official solution or the answer key.

## Problems with several parts

If a problem has parts (a), (b), (c) with separate answers, list the response types and the
answers in the same order:

    * answer:T,N,N
    * responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

This is how the Polish OMJ tests are marked. **Known limitation:** the RDF store does not
keep the order or repeated values, so from this example it only has the answers `T` and
`N`. *Proposal:* turn every part into its own problem part (`eliozo:ProblemPart`) with its
own `answer` and `responseFormat`; then no special rule for lists is needed.

## The format belongs to the original competition

The response type of a problem records how the **original competition** asked for the
answer. An olympiad problem with the answer 42 stays `RSP_SolutionFull`. When the problem is
reused, the new test may choose another format; the problem itself does not change.

| Belongs to the problem | Belongs to the test or exam |
|---|---|
| `questionType`, `answer`, `answerUnit` | how much justification is required |
| the answer options, if they are a part of the text | points and time |
| the format used in the original competition | the format used this time |

* **"A number and a short explanation"** does not need a composite label.
  `RSP_SolutionBrief` already means an answer with a brief justification, and `answer`
  shows whether it is a number. The number can be checked automatically and the explanation
  marked separately.
* **If the question itself changes** (e.g. "find $m+n$" instead of a fraction $\frac{m}{n}$,
  or new answer options), it is a new variant of the problem with its own `answer`.
* **If the explanation is the task itself** ("explain why this method works"), this is a
  matter of the question type, not of the response type.

*Proposal:* a test could give its format once for all its problems and override it for
single ones. The order would then be: the test item, the whole test, the original format of
the problem.

## Checking the notation (proposal)

Some competitions prescribe the notation: in the AIME the answer is an integer from 0 to
999, elsewhere it is a decimal with two digits after the point. This could be described by an
optional property `answerPattern` with a regular expression. It is **not used yet**.

| Notation | `answerPattern` |
|---|---|
| three digits (AIME) | `[0-9]{3}` |
| an integer | `-?[0-9]+` |
| a fraction | `-?[0-9]+/[1-9][0-9]*` |
| two decimal places | `-?[0-9]+[.,][0-9]{2}` |
| a binary number | `[01]+` |

* The pattern checks only whether the answer is **well formed**, not whether it is correct.
  Correctness is decided by comparing with `answer`: as numbers if it is a number, otherwise
  as text or by a person.
* The pattern comes from the instructions of the competition, not from the answer:
  `[0-9]{2}` would give away that the answer has two digits.
* It is enough to give it once for the whole competition; a single problem may override it.
* A separate property "integer, fraction or decimal" is not needed, because the pattern
  already tells this.

Related: the [question type](/content/ontology_question_types) tells which parts a full
solution would need, so it is also given to test problems. Problems for a new test with
numeric answers can be looked for among all problems whose `answer` is a number, whatever
their response type.
