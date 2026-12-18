# Memory notes

Three artefacts, three jobs. Do not merge them — a document that tries to be
both a reference and a self-test is good at neither.

| Artefact | Job | When used |
|---|---|---|
| Memory note | Compress a topic to its retrievable core | Written at the end of each topic |
| Flashcards | Force active recall | Daily, 10 minutes |
| Exam drill | Rehearse application under pressure | Week before the exam |

## Memory note (per topic)

3–5 lines, written immediately after teaching the topic. Appended to the topic
file and rolled up into the unit's `MEMORY-NOTES.md`.

```markdown
> **Bayes' theorem**
> **Is:** updating a belief after seeing evidence.
> **Formula:** P(A|B) = P(B|A)·P(A) / P(B)
> **Reach for it when:** you know P(evidence | cause) but need P(cause | evidence).
> **Trap:** a rare prior swamps a good test — most positives can still be false.
```

Four fields, always in this order: what it is, the formula or rule, the trigger
that tells you to use it, and the trap. The **trigger** field is the one most
notes omit and the one that decides exam performance — students usually know the
formulas and fail to recognise which problem calls for which.

Add a fifth `**Mnemonic:**` line only when a genuinely good one exists. A
strained mnemonic is one more thing to forget.

## Unit memory notes

`<unit_folder>/MEMORY-NOTES.md` — every topic's memory note in syllabus order,
preceded by:

- **The unit in three sentences.** What it is about, why it exists, what it
  enables.
- **The spine.** A short chain showing how topics connect:
  `random variables → distributions → expectation → estimators → confidence intervals`.
  Isolated facts decay; a chain lets the learner reconstruct a forgotten link
  from its neighbours.
- **Symbol table.** Every symbol used in the unit, with its meaning and the
  topic that introduced it. Cheap to produce, disproportionately useful.

Target one page. If it runs to three, it has become a summary rather than a
memory note, and it will not get reread.

## Flashcards

`<unit_folder>/FLASHCARDS.md` — one card per line, `Question | Answer`, so it
pastes straight into Anki or Quizlet as CSV.

```
What does the bar in P(A|B) mean? | "given that" — B is known to have happened
When do you reach for Bayes' theorem? | You have P(evidence|cause), you need P(cause|evidence)
A test is 99% accurate for a 1-in-10,000 disease. Most positives are... | false positives — the prior dominates
```

Rules that make cards actually work:

- **One fact per card.** A card asking for three things gets half-remembered and
  marked correct.
- **Question first, and make it answerable.** "Bayes' theorem" is a topic label,
  not a question. "What does Bayes' theorem let you swap?" is a question.
- **Mostly application, not definition.** Cards that ask *when* and *why* beat
  cards that ask *what*, because exams and real work ask when and why.
- **No card the learner cannot answer from what was taught.** Cards referencing
  untaught material train helplessness.

Aim for 8–15 cards per unit. More than that and the deck stops getting reviewed.

## Exam drill

`<unit_folder>/EXAM-DRILL.md` — 8–12 questions, roughly: 3 recall, 5
application, 2 that combine this unit with an earlier one. Match the format of
the learner's actual exam if known.

Put all answers in a section at the bottom under a `<details>` block or a clear
`--- ANSWERS ---` divider, so the learner can attempt the questions honestly.
Answers visible beside questions convert a test into a reading exercise.

For each answer include a one-line note on *why* the wrong instinct is wrong —
that is where the teaching happens on a second pass.

## Spaced review

Retention comes from revisiting on a widening schedule, not from rereading.
Before starting each new unit, quiz three items from the unit before last. When
the learner asks to revise, prefer the questions they previously got wrong; keep
a short list of these in `PROGRESS.md`.
