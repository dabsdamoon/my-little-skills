# paper-review evaluation loop

The loop asks one question: is a paper revised from a `paper-review` report
better than the same paper revised from an unguided review, and better than
the paper as it was?

## Roles and models

`roles.json` fixes the model for every role. Whoever launches an agent reads
the model from `harness.py prompt <role>` and passes it explicitly; an agent
is never started with an inherited model.

| Step | Role | Model | Why |
|---|---|---|---|
| 1 | Render, shuffle labels, tally | none (`scripts/harness.py`) | No judgment involved |
| 2 | `reviewer` (with the skill), `reviewer_control` (without) | from `roles.json` | The skill has to work on the model it will be used with |
| 3 | `reviser` | from `roles.json` | Applies replacement text the review already wrote |
| 4 | `judge`, two independent runs | from `roles.json` | Scores against a facts sheet; two runs average out one judge's taste |
| 5 | Read the tally, edit the skill | the top model, in the main session | The one step that decides what changes |

A reviewer run on the top model is an optional ceiling check. Record it in
`runs.jsonl` with a note, and do not mix its scores with the default arm.

## Fixture

One folder per test paper: `manuscript.md`, `manuscript.pdf`, `evidence/`,
`writing-brief.md`. Beside it, `facts.md` (reference numbers and design facts
the judge checks against) and `rubric.md` (the criteria, one per line). The
reviewer and reviser never see `facts.md` or `rubric.md`.

## One round

1. `harness.py prompt reviewer --fixture F --run-dir R --skill-dir <snapshot>`;
   launch the agent with the printed model and prompt file. Do the same for
   `reviewer_control` in its own run directory for the control arm.
2. `harness.py prompt reviser --fixture F --run-dir R --render-command "..."`;
   launch it. The reviser reads only the review, the draft, and the evidence.
3. `harness.py judging J1 --facts ... --rubric ... original=... control=... skill=...`,
   and again for `J2` (labels are reshuffled each time). Launch one judge per
   folder.
4. `harness.py tally J1 J2`.
5. `harness.py log runs.jsonl ...` for every agent run.
6. Snapshot the skill folder before each round, so a run can be traced to the
   version it used.

## Reading the result

- Compare manuscripts only within one judging round. Scores from different
  judges or different judge models are not on one scale.
- A difference of one point between two manuscripts is inside judge noise.
- Change the skill only for a deduction that both judges name, or that the
  reviser's change log shows the review caused.
- A skill tuned on one paper is checked on a second paper before the result is
  reported as an effect of the skill.
