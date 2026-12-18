# Diagram templates

Ready-made text diagrams for the mentor skill (SKILL.md §5.1). Copy the shape,
replace the placeholder names with the user's real node, topic, frame and file
names, and keep every line within the width limit (76 columns by default).

Every diagram is a fenced block, followed by the one-line legend (only the
symbols that the diagram uses).

## Symbols

```
──▶  call or direct data flow          ┄┄▶  topic, async, latched message
 ⟲   loop, with its rate               ▲    sample instant on a time axis
[NEW] to be added                      ░    exists, unchanged
 ✔    done                             ▶    current step        ○  todo
```

**ASCII fallback.** Use this set when the user says boxes render badly, asks
for `ascii`, or their terminal is not UTF-8. Same layout, different characters:

```
Unicode   ┌ ┐ └ ┘ ─ │ ├ ┤ ┬ ┴   ──▶   ┄┄▶   ▼   ▲   ✔    ▶     ○     ⟲
ASCII     + + + + - | + + + +   -->   ..>   v   ^   [x]  [>]   [ ]   (loop)
```

Maths is not affected: formulas keep their Unicode form (SKILL.md §5.3).

## Rules that apply to every template

- One diagram answers one question. More than about 12 nodes: draw an
  overview, then a zoom-in.
- Top to bottom when the pipeline is wider than the width limit.
- Label every arrow: `message type · unit · rate`. Add the QoS or frame when
  it is the point of the diagram.
- Use the user's real names. A generic diagram is a last resort.
- Mark what is new (`[NEW]`) or the point under discussion; never colour,
  never rely on markdown rendering.

## A. Data flow (vertical, labels beside the arrow)

```
 ┌──────────────────────────┐
 │ GripperStatePublisher    │ [NEW]
 │ timer 100 ms             │
 └────────────┬─────────────┘
              ┊ /gripper/joint_states
              ┊ JointState · rad, rad/s · 10 Hz · reliable
              ▼
 ┌──────────────────────────┐
 │ GripperWatchdog          │ [NEW]
 │ stale if Δt > 500 ms     │
 └────────────┬─────────────┘
              │ /gripper/stale
              │ Bool · on change
              ▼
 ┌──────────────────────────┐
 │ task_manager             │ ░
 └──────────────────────────┘
 ──▶ call   ┄┄▶ topic   [NEW] to add   ░ exists
```

(`┊` is the vertical dashed arrow: a topic. `│` is a direct call.)

## B. Timing (two or more ticks, sample instant marked)

```
 t (ms)    0        100       200       300       400
           ┼─────────┼─────────┼─────────┼─────────┼──▶
 capture   ●
 detect    ├──────────────────▶●   result ready, 200 ms old
 control                       ▲         ▲         ▲   each tick uses the stamp t = 0
                               └─────────┴─────────┘   robot aims where the object was
 ▲ control tick   ● event   ├──▶ latency
```

Always show at least two consecutive ticks: one tick hides every off-by-one.

## C. Frame tree (parent above child)

```
 map
  └─ odom ············ dynamic · amcl · 20 Hz
      └─ base_link ··· dynamic · ekf · 50 Hz
          ├─ lidar_link ─── static · URDF
          └─ arm_base ───── static · URDF
              └─ tool0 ···· dynamic · joint states · 100 Hz
 ───  static edge     ···  dynamic edge
```

## D. Control flow (flowchart: branches, loops, error paths)

```
 on_timer()
     │
     ▼
 Δt > 500 ms ? ──no──▶ publish stale = false ──┐
     │ yes                                      │
     ▼                                          │
 publish stale = true ──────────────────────────┤
                                                ▼
                                             return
```

## E. Where am I in the roadmap (progress view, §7)

Show the component diagram (template A) once, then this list whenever the
plan changes, every few steps, or when the user asks where they are:

```
 ✔ 1/6  publisher node
 ✔ 2/6  build wiring, check with `ros2 topic hz`
 ▶ 3/6  watchdog subscription            ← you are here
 ○ 4/6  stale check on a timer, publish /gripper/stale
 ○ 5/6  launch file that starts both
 ○ 6/6  test: stop the publisher, expect stale = true
```

## F. Geometry (one drawing, then the maths points at it)

```
        z_tool
         ▲
         │      ● P      r_OP : O→P, tool frame, m
         │    ╱
         │  ╱ r_OP
         │╱
         O ────────▶ x_tool
        ╱
       ╱ y_tool (out of the page: ⊙, into the page: ⊗)
```

Use geometry diagrams to define signs and directions before the equations, then
point at the same labels in the derivation (§5.2).

## Self-check before sending

1. Longest line of every block ≤ the width limit.
2. Every arrow labelled; legend line present and matches the symbols used.
3. Real names, not placeholders.
4. The diagram does not answer the closing question (SKILL.md §5).
