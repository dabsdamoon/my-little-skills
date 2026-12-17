# GPT-6.2 and GPT-6.3 Astra at medium effort — 2026-12-12

**Result: 6.2 Astra answered more hard cases correctly; the bundled pilot was a
ceiling.** All runs used `gpt-6.2-astra` and `gpt-6.3-astra` at `medium` effort
through Codex CLI `0.177.3` with ChatGPT subscription login. No API billing was used.

## Bundled text pilot (`assets/text-pilot.json`)

Both models scored 24/24 in both trials, so the pilot cannot rank them. 6.3 reported
fewer output tokens (about 290 against 360) and a shorter mean CLI time (10.3 s
against 11.9 s). Two trials per model do not establish an efficiency difference.

## Hard suite (`assets/hard-text-v1.json`)

The suite was written for this comparison after the pilot hit the ceiling. Its
answer key was computed by `scripts/build_hard_text_v1.py`, and an independent solver
re-derived all 24 answers before any contestant call. One wording ambiguity that the
solver found (which amendment applies to a taxi trip dated the day before its
effective date) was fixed before freezing; the key did not change.

| Run | Model | Trial scores | Total |
|---|---|---|---:|
| 1 | `gpt-6.2-astra` | 24, 23 | 47/48 |
| 1 | `gpt-6.3-astra` | 22, N/A | 22/24 |
| 2 | `gpt-6.2-astra` | 24, 24, 22 | 70/72 |
| 2 | `gpt-6.3-astra` | 20, 21, 23 | 64/72 |

In run 1 the host went to sleep during 6.3's second trial. The CLI process stalled
on a dead connection and was terminated after the host woke, so that trial is N/A
and was not retried inside the experiment. Run 2 is a new experiment with three
trials per model; all six calls completed. Order was ABBA-style alternation.

Failures:

- `gpt-6.3-astra` answered K1 (count syllables with a final consonant) as 26
  instead of 27 in all four completed trials. `gpt-6.2-astra` answered it
  correctly in all five.
- 6.3 also missed M2, M3, P1, P2 and S2 once or twice each. 6.2 missed M2 twice
  and S2 once.
- Both models gave the same wrong M2 tiling count (57995 against 99621). The key
  was rechecked by two independent implementations and small-case values.

Mean reasoning tokens in run 2 were about 4,280 for 6.2 and 3,060 for 6.3, with
mean CLI times of 125 s and 112 s. The same requested effort is not equal compute:
6.3 used roughly 30% fewer reasoning tokens. The results show what each model does
at `medium`, not which model is better at matched compute.

## Limits

24 unique cases, batched in one response per trial. Repeated trials are not new
questions, and one case (K1) accounts for three of 6.3's eight lost points in run
2. Only four cases are in Korean. Code generation, agentic work and long context
were not measured here. Model IDs are requested aliases, not verified snapshots.

[evidence.json](evidence.json) preserves settings, frozen hashes, per-trial scores,
failed cases with actual answers, usage and times, without local paths or account
details. Raw events and HTML reports remain in the worktree's ignored `output/`.
