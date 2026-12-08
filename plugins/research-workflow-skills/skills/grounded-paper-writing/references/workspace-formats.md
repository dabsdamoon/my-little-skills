# Workspace formats

The example values describe a hypothetical speech recognition paper
("FrameSkip", streaming ASR that skips redundant audio frames). Replace them
with the paper's own records.

## writing-brief.md (optional, author-owned)

```markdown
# Writing brief: <paper>

- Venue and track:
- Takeaway in one sentence:
- Emphasis (what comes first):
- Must include:
- Must not claim:
- Exemplars and what to learn from them (structure, framing, limitation style):
- Audience and terms to define:
- Workspace directory, if not paper-writing/:
```

Only the author fills this in. When it is missing, record `[ASSUMED]` values in
`structure.md` and offer this template at handoff.

## evidence-ledger.md

The `id` and `status` column names are read by `scripts/check_manuscript.py`.

```markdown
## Evidence

| id | artifact and location | values | setting |
|---|---|---|---|
| E1 | results/wer.csv, row LibriSpeech-clean, cols wer_mean/std | FrameSkip 4.1±0.1, full 4.0±0.1 | 3 seeds, 960h train |
| E2 | results/latency.csv, row frameskip | p50 41 ms vs full 97 ms | 1x A100, batch 1 |
| E3 | results/wer.csv, row noisy-far | FrameSkip 14.9±0.3, full 12.2±0.2 | 3 seeds |
| E4 | notes/plan.md, line 12 | "should transfer to Mandarin" | not run |

## Measures

| id | measure or material | produced by | procedure and categories | shown and withheld | checked by | artifact |
|---|---|---|---|---|---|---|
| M1 | WER | scripts/score.py, sclite 2.10 | corpus reference transcripts; substitutions, deletions, insertions | hypothesis and reference | no check needed (deterministic script) | results/wer.csv header |
| M2 | error type on 20 far-field utterances | not recorded | dropped word, substituted word, other | both systems' output, system names visible | not recorded | notes/errors.md |
| M3 | release of code, checkpoints, and error labels | not recorded | | | | |

## Claims

| id | allowed wording | forbidden stronger wording | support | status |
|---|---|---|---|---|
| C1 | WER within seed variation of full decoding on clean speech | "no accuracy loss" | E1 | scoped |
| C2 | 2.4x lower p50 latency (97/41) on one A100 at batch 1 | "2.4x faster in general" | E2 | supported |
| C3 | 2.7 points higher WER on noisy far-field speech | | E3 | supported |
| C4 | transfers to Mandarin | | E4 | hypothesis |
| C5 | in 2 of the 20 labeled far-field utterances a skipped frame removed a whole word | "FrameSkip drops words in noise", "often" | E3, M2 | scoped |
```

`M#` rows have no status column. The script warns on every ledger row that
contains `not recorded`, and the warning stays until the author supplies the
fact.

## citations.md

```markdown
| key | status | sources checked | claim checked | note |
|---|---|---|---|---|
| graves2006ctc | verified | Semantic Scholar, CrossRef DOI | yes: CTC objective, Sec. 3 | |
| smith2022skip | exists-unchecked | Semantic Scholar, arXiv | no | general attribution only |
| lee2021fastasr | unverified | Semantic Scholar, CrossRef | no | no match for title or authors |

## Search leads
- "frame rate reduction streaming ASR", likely 2019-2022, Interspeech

## Novelty searches
- "learned frame skipping CTC": Semantic Scholar and arXiv, 2026-12-07, closest: smith2022skip (fixed-rate skipping)
```

Status values: `verified`, `exists-unchecked`, `unverified`.

## patterns.md

```markdown
### P1 Cost before method
- Anchor: exemplars/budget-reading.md, Sec. 1 para 1: "Reading every retrieved passage is the default ... and it is expensive"
- Move: name the default practice, then state its cost in the reader's terms, before any mention of the method.
- Apply here: open with full-frame decoding as the default and E2's latency as its cost.
- Do not borrow: the wording; the exemplar's claim that "most passages contribute nothing".
```

Quotes in anchors are at most 15 words. A move is stated so that it could
apply to a paper on a different topic.

## structure.md

```markdown
## Assumptions            (only when there is no brief)
- Venue: Interspeech [ASSUMED]
- Takeaway: ... [ASSUMED]

## Decision
- Intent: brief line 3, "latency first, accuracy second"
- Result shape: cost-for-parity (C1, C2), with a regime exception (C3)
- Structure: efficiency-first
- Rejected: method paper (no uniform gain: C3); trade-off paper (C3 is one condition, not a regime the paper studies)
- Headline phenomenon: latency of full-frame decoding (title, abstract sentence 1). Basis: count, C2 (97 vs 41 ms p50)
- Conflicts with the brief: none

## Section plan
1. Introduction: C2, C1, C3; worked example on utterance ff-07 (what full and skipped decoding received, and its reference transcript)
2. Method: design description, no result claims
3. Experiments: C1, C2, C3; latency setup from E2
4. Limitations: C3, C4 as future work
5. Conclusion: C2 within the scope set by C1 and C3
6. Availability statement: M3
```

## intros/comparison.md

```markdown
| | A | B | C |
|---|---|---|---|
| Axes | problem-first; weak result in own paragraph | result-first; weak result scoped in contributions | question-first |
| Claims used | C1 C2 C3 | C1 C2 C3 | C1 C2 C3 |
| Claims left out and why | C4 hypothesis | C4 hypothesis | C4 hypothesis |
| Where C3 appears | para 5 | contribution 3 | para 4 |
| Overclaim risk | low | medium: "2.4x" in sentence 1 before its setting | low |
| Fit to brief or assumptions | latency first: yes | yes | partly: question delays the number |
| What a reviewer meets first | the cost problem | the latency number | the question |

Recommendation: A, because ... The choice is the author's.
```

## verification.md

```markdown
## Script
<pasted output of scripts/check_manuscript.py>

## Manual checks
- Numbers vs ledger: ok, except ...
- Allowed wording: ok
- Brief must and must-not: ok

## Measures (gates 1 and 2)
| measure in abstract or Results | M# | procedure described in | first reported in | provenance gaps |
|---|---|---|---|---|
| WER | M1 | Sec. 4.1 | Table 1 | none |
| error types | M2 | Sec. 4.3 | Sec. 5.3 | labeler and check not recorded: "We do not report who labeled the utterances" in Limitations |
| materials release | M3 | Availability statement | | not recorded: the statement says the labels are not yet released |

## Headline phenomenon (gate 3)
- Named in the title and abstract sentence 1: latency of full-frame decoding
- Basis: count, C2. (For a case-only basis write: "cases only, 2 utterances (C5); every sentence gives the number; not counted, stated in Limitations".)
- Outcome categories: M2 counts reported in a sentence in Sec. 5.3 (dropped 2, substituted 11, other 7 of 20); "dropped word" is the category that covers C5
- First result in the abstract: C2, the comparison the Discussion defends; closing claim rests on "97 vs 41 ms" in the abstract; widest table has 6 columns

## Attribution checks (gate 4)
| paragraph | outcome | component it is placed beside | same items without the component | paragraph says so |
|---|---|---|---|---|
| Sec. 5.3 para 2 | far-field substitutions | frame skipping | full decoding substitutes on 8 of the same 11 utterances (E3) | yes |

## Worked example (gate 5)
- Utterance ff-07, Sec. 1 para 2, before Table 1; discussed again in Sec. 5.3

## Open items for the author
- [CITATION NEEDED: frame-rate reduction prior work] in intro para 2
- AUTHOR INPUT NEEDED: who labeled the 20 far-field utterances and whether a second person checked (Limitations: "We do not report who labeled the utterances")
- AUTHOR INPUT NEEDED: where code, checkpoints, and error labels will be released (the availability statement says the labels are not yet released)
- results/latency.csv says A100, notes/setup.md says A10G: hardware left out of the paper; which one ran?
- Venue is [ASSUMED]; confirm
```

Write "none" in a gate's table only after checking: a paper with no
categorical judgments says so in the headline slot, and a paper that links no
outcome to a component says so in the attribution slot.
