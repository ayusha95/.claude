# Visual patterns

Pick the visual form from the *shape of the concept*, not from habit. A
flowchart drawn for something that isn't a process actively misleads.

## Concept type → visual form

| The concept is... | Draw | Why |
|---|---|---|
| A process with ordered steps | Flowchart, top-to-bottom | Order and branching are the content |
| A choice between methods | Decision tree with the deciding question on each edge | Answers "which one do I use?", the actual exam skill |
| A hierarchy or taxonomy | Nested boxes or a tree | Containment is visible, not stated |
| Two things being compared | Side-by-side panels, same axes, same scale | Forces like-for-like |
| A tradeoff | 2×2 grid with named quadrants | Shows you can't have both |
| A distribution or spread | Number line or curve with shaded regions | Where the mass sits is the point |
| Matrix or vector operations | Grid with one worked cell arrowed out | Index bookkeeping is the hard part |
| An algorithm's execution | Trace table — one row per iteration, columns for each variable | Makes state change concrete |
| A pipeline or architecture | Left-to-right boxes with labelled arrows showing data shape | Interfaces matter more than internals |
| Relationships between entities | Node-and-edge graph | Topology is the content |
| Something over time | Timeline or a small line chart | |
| A layered system | Horizontal stacked bands, lowest layer at the bottom | Matches how people say "on top of" |

## Rendering

Use the visualizer tool so the visual appears inline in the conversation, next
to the prose it supports. For anything the learner should keep, also save it
into the unit folder — as an SVG file, or as a Mermaid block inside the topic's
markdown so it survives outside the chat.

## Quality bar

**A visual must add information the prose did not.** Redrawing a sentence as a
box with the sentence in it is worse than nothing: it costs attention and
returns none. Before rendering, ask what the learner can see here that they
could not read.

Concretely:

- **Label the axes and the arrows.** An unlabelled arrow can mean "causes",
  "then", "contains", or "converts to". Say which.
- **Use real numbers when the topic has them.** A flowchart of gradient descent
  is fine; a flowchart annotated with the actual values at each step is much
  better.
- **One idea per visual.** Two diagrams beat one crowded diagram. If a legend is
  needed to parse it, it is too dense.
- **Keep colour meaningful.** Colour should encode something (correct/incorrect,
  train/test, before/after), not decorate. Never rely on colour alone — repeat
  the distinction in the label, both for clarity and for colour-blind readers.
- **Mirror the notes' own notation.** If the notes call it θ, do not call it w.
  The learner must recognise the diagram when they see the notes again.

## Worked-example annotations

For step-heavy topics — derivations, algorithms, proofs — the highest-value
visual is usually not a diagram at all. It is the worked example laid out with
each line annotated to the right explaining what changed and why:

```
E = Σ(y - ŷ)²                 ← start: total squared error
∂E/∂w = Σ 2(y - ŷ)(-x)        ← chain rule; the -x is dŷ/dw
w ← w - α·∂E/∂w               ← step downhill; α controls step size
```

This is the form that most reliably closes the "I can follow it but I couldn't
reproduce it" gap.
