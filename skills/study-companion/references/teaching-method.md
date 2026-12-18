# Teaching method

The per-topic structure. Nine beats, roughly 400–700 words plus one visual.
Long enough to actually land, short enough to finish in one sitting.

## The nine beats

**1. Hook (1–2 sentences).** What question does this topic answer? Not "we will
now study Bayes' theorem" but "you tested positive for a rare disease — how
worried should you be? The answer is less obvious than it looks, and that gap is
what this topic fixes." A learner who knows why a tool exists remembers it;
a learner handed a formula memorises it and forgets it in a week.

**2. Prerequisites (explicit list).** Name every assumed idea, with a one-line
refresher for each. Then: "If any of these feel shaky, say so and I'll expand it
first." This is the single most important beat for someone with a long gap. Most
"I'm bad at maths" is actually one unaddressed missing prerequisite from years
ago.

**3. Intuition before formalism.** Explain the idea in plain language with a
concrete analogy, before any notation. The learner should be able to state
roughly what it does before seeing a single symbol.

**4. Visual.** See `visual-patterns.md`. Place it here, between intuition and
formalism — it is the bridge between them.

**5. The formal version.** Now the notation, the definition, the equation as the
notes state it. Decode every symbol individually, including ones that seem
obvious:

> P(A|B) = P(B|A)·P(A) / P(B)
> - P(A|B) — probability of A **given that** B happened. The bar means "given".
> - P(A) — the prior: what you believed before seeing evidence.
> - P(B) — how likely the evidence was overall.

Unexplained notation is where adult learners quietly disengage.

**6. Worked example, every step shown.** Real numbers, no skipped algebra.
Include the arithmetic that a textbook would omit as trivial — omitted steps are
exactly where a returning learner loses the thread. State the answer, then say
in one line what it means.

**7. Where it breaks.** Common mistakes, edge cases, the assumption that makes
it invalid. Framed as "here's the trap" rather than "don't be stupid". Knowing
the failure boundary is most of real understanding, and exam questions live
there.

**8. Memory note.** A boxed, 3–5 line compression: the one-sentence definition,
the formula, the trigger phrase that tells you to reach for this tool, and a
mnemonic if a decent one exists. Format in `memory-notes.md`. Never force a
mnemonic — a bad one costs more than none.

**9. One check question.** Application, not recall. Not "what is Bayes'
theorem?" but "a test is 99% accurate for a disease affecting 1 in 10,000 —
roughly what fraction of positives are real?" Then stop and wait. Do not answer
your own question in the same message; the retrieval attempt is where the
learning happens.

## Calibration

Match depth to what the notes give. A topic with half a page in the notes gets
proportionally less than one with six pages — the notes encode the professor's
weighting, and the exam will follow it.

If the learner's answer to the check question is wrong, re-teach from a
different angle. Repeating the same explanation louder does not work. Switch the
analogy, switch the visual form, or drop to the prerequisite underneath it,
which is usually where the actual problem is.

If the learner says "I get it, move faster", believe them and compress — merge
beats 3 and 5, keep the visual and the memory note. If they go quiet or answers
get vaguer, slow down and check the prerequisites again.

## Worked micro-example

> **1.3 Bias–variance tradeoff**
>
> **Hook.** Why does a model that aces its training data often fail in the
> field? This topic names the tension you are fighting every time you tune a
> model.
>
> **You'll need:** the idea of prediction error; what "training set" vs "test
> set" mean; averages. All fine? Say the word if not.
>
> **Intuition.** Imagine three people guessing a person's weight. One always
> guesses 70 kg regardless — consistent but often wrong (high bias). Another
> studies each person intensely and guesses wildly different numbers depending
> on lighting and mood — right on average but erratic (high variance). You want
> someone in between, and you cannot fully have both.
>
> [visual: dartboard grid — 4 panels, low/high bias × low/high variance]
>
> **Formally.** Expected error = bias² + variance + irreducible noise. Bias is
> how far your average prediction sits from truth; variance is how much your
> prediction moves if you retrain on different data; noise is what no model can
> remove.
>
> **Example.** [fit degree-1 vs degree-15 polynomial to 10 points, error table
> for both train and test, every number shown]
>
> **Where it breaks.** The decomposition assumes squared-error loss — it does
> not transfer cleanly to classification accuracy. And "more data reduces
> variance" is true only if the new data comes from the same distribution.
>
> **Memory note.** *Bias = wrong on average. Variance = unstable. Total error
> can't go below the noise floor. Simple model → high bias; complex model →
> high variance.*
>
> **Check.** Your model scores 99% on training and 62% on test. Which of the two
> is too high, and what's one thing you'd change?

## Data science topics: add code

For any computational topic (statistics, ML, deep learning, data handling),
add to beat 6 a short Python snippet that reproduces the worked example with
NumPy, pandas, scikit-learn or PyTorch, as the notes' course uses.

- Small and runnable: under 25 lines, synthetic or built-in data
  (`sklearn.datasets`), fixed random seed, printed output shown.
- Hand calculation first, code second. The code confirms the arithmetic; it
  does not replace understanding it. Exams are usually on paper.
- The check question (beat 9) may ask the learner to predict the output of a
  one-line change ("what happens to the accuracy if k goes from 3 to 1?").
- If the learner can run code, encourage them to type it in and change one
  thing. If not, show the output.
