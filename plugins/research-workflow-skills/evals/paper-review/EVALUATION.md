# paper-review: development runs, 2026-12-07

These runs were made while the skill was being written, before `roles.json`
existed. Every agent in them, judges included, ran on Fable. The protocol now
runs each role on the model `roles.json` names and keeps the main session's
model for the skill-editing step. Read these numbers as "what the skill does
with a Fable reviewer", not as the default configuration.

## Setup

- Test paper: a 2,769-word draft of an unpublished empirical NLP study (a paired
  evaluation of several generation pipelines), written earlier by `grounded-paper-writing` v1.0.0,
  with its 21 evidence files and writing brief.
- Arms: the draft as written; the draft revised from an unguided review; the
  draft revised from a `paper-review` report (v0.1.0, then v0.2.0).
- Reviser: same prompt in every arm.
- Judges: fresh agents, blind, labels reshuffled per judge, five criteria
  scored 1 to 5 against a facts sheet (accuracy, abstract and contribution,
  method and reproducibility, alternatives and limitations, readability).

## Totals out of 25

| Manuscript | Round 1, judge A | Round 1, judge B | Round 2, judge A | Round 2, judge B |
|---|---:|---:|---:|---:|
| As written | 16 | 16 | 15 | 15 |
| Revised from an unguided review | 20 | 21 | 20 | 20 |
| Revised from `paper-review` v0.1.0 | 21 | 22 | 21 | 21 |
| Revised from `paper-review` v0.2.0 | | | 23 | 24 |

No judge found a number that contradicted the facts sheet in any manuscript.

## What each version changed

- v0.1.0 against the unguided review: the report ranked its findings, capped
  the fix-first list at seven, and sent reproduction detail to appendices. The
  revision came out at 5,689 words against 7,791, and scored higher on accuracy
  and readability. It scored lower on alternatives and limitations (4 against
  5): the unguided review had named a scoring-pass confound and a truncated
  input that the skill's report did not.
- v0.2.0: a rival-explanations table outside the cap, a check of the abstract
  against the plainest pattern in the results table, a design figure, a trace
  of the reviewer's own replacement text, a dependents check before removals.
- v0.3.0: both round-2 judges named the same defect in the v0.2.0 revision, a
  heading and a contribution sentence that ranked conditions on a pooled total
  ("the baseline was not beaten"). The pattern step introduced in v0.2.0 caused
  it; v0.3.0 requires the pattern to carry its scope and holds proposed
  headings to the proposed limitations.

## Round 3, 2026-12-08: held-out draft, Sonnet roles

- Test paper: a second draft of the same study (2,924 words, written by
  `scholar-ml-paper-writing`), not used while the skill was written.
- Every agent ran on Sonnet, from `roles.json`: two reviewers (skill v0.3.0,
  unguided), three revisers, two judges. One extra arm revises from the
  v0.3.0 review a Fable reviewer wrote of the same draft, as a ceiling check.
- 868,924 tokens for the seven runs (`runs.jsonl`).

| Manuscript | Words | Judge A | Judge B | Mean |
|---|---:|---:|---:|---:|
| As written | 2,924 | 19 | 18 | 18.5 |
| Revised from an unguided Sonnet review | 4,504 | 22 | 20 | 21.0 |
| Revised from a `paper-review` v0.3.0 Sonnet review | 4,115 | 23 | 21 | 22.0 |
| Revised from a `paper-review` v0.3.0 Fable review (ceiling) | 6,938 | 23 | 22 | 22.5 |

Judge B found one factual error, in the unguided arm: it said only one
condition beat the baseline on a subset where a second condition did too. The skill arm
stated that pattern with its scope, and neither judge named an overclaimed
heading in it, the defect v0.3.0 targeted.

The skill arm beat the unguided arm by one point with both judges, which is
inside judge noise. It came within half a point of the Fable-review arm at 59%
of its length.

Both judges named two deductions in the skill arm, and v0.4.0 answers both:

- No prompts, item list, or code and data location. The Fable review asked for
  appendices with the prompts and the item list; the Sonnet review did
  not, although V2 lists them. v0.4.0 adds a Reproducibility table to the
  report, one row per V2 item, outside the fix-first cap.
- A sentence the review wrote pointed to Appendix Table A1 for a one-item
  result the table only totalled. v0.4.0 holds a proposed sentence that cites
  a table or figure to what a reader can find there.

The Sonnet reviewer also reported that the Verdict definition left a gap that
needs the author's answer between revise and not ready; v0.4.0 says it stays
revise.

## Round 4, 2026-12-08: v0.4.0 and v0.4.1 on the held-out draft

- The v0.4.0 review filled the Reproducibility table, but its reviser applied
  none of the rows: they were "not review findings". The skill told the
  reviewer that the reviser applies every row; the reviser never reads the
  skill. v0.4.1 puts that instruction in the table's heading, which the report
  keeps verbatim. The v0.4.0 revision was not judged.
- The v0.4.1 reviser applied the rows: appendices with the item list,
  settings, prompts and validator rules, and gap sentences for the reviewer's
  identity and the code location.
- Two new Sonnet judges scored five manuscripts; the four from round 3 were
  reused unchanged. 855,229 tokens for the round, including the unjudged
  v0.4.0 arm.

| Manuscript | Words | Judge A | Judge B | Mean | Method and reproducibility |
|---|---:|---:|---:|---:|---|
| As written | 2,924 | 18 | 17 | 17.5 | 3, 3 |
| Revised from an unguided Sonnet review | 4,504 | 21 | 20 | 20.5 | 4, 4 |
| Revised from a v0.3.0 Sonnet review | 4,115 | 22 | 22 | 22.0 | 4, 3 |
| Revised from a v0.4.1 Sonnet review | 6,106 | 22 | 23 | 22.5 | 5, 5 |
| Revised from a v0.3.0 Fable review (ceiling) | 6,938 | 22 | 21 | 21.5 | 5, 5 |

The unguided arm again carried the one factual error (judge B: two
conditions' counts swapped). v0.4.1 raised the reproducibility
score both judges gave from 4 and 3 to 5 and 5, at the cost of a 299-word
abstract with 29 numbers (the draft's had 204 and 15). Both judges named the
abstract as its most needed revision, and the round-3 judges had said the same
of the skill arms. v0.4.2 caps a proposed abstract at about 200 words and 15
numbers.

## Round 5, 2026-12-08: v0.4.2 on the held-out draft

- One Sonnet reviewer (v0.4.2), one reviser, two new Sonnet judges over four
  manuscripts; the as-written, unguided and v0.4.1 manuscripts were reused.
  476,955 tokens.
- The v0.4.2 review proposed sentence replacements rather than a whole new
  abstract. The revised abstract came out at 155 words and 17 numbers (v0.4.1:
  299 and 29), and the reproducibility appendices stayed in.

| Manuscript | Words | Judge A | Judge B | Mean | Abstract and contribution |
|---|---:|---:|---:|---:|---|
| As written | 2,924 | 16 | 19 | 17.5 | 3, 4 |
| Revised from an unguided Sonnet review | 4,504 | 22 | 22 | 22.0 | 4, 4 |
| Revised from a v0.4.1 Sonnet review | 6,106 | 23 | 23 | 23.0 | 4, 4 |
| Revised from a v0.4.2 Sonnet review | 5,510 | 25 | 22 | 23.5 | 5, 4 |

The judges split on v0.4.2 against v0.4.1 (A: 25 against 23; B: 22 against
23), so the two are not separable. Judge B's most needed revision for v0.4.2
was to put two more caveats in the abstract, which
pulls against the length cap; judge A gave the abstract 5. No deduction was
named by both judges, so the skill was not changed. Judge A read pages 1 to 10
of the two 12-page manuscripts, the skill arms, and not their last appendix
pages. Neither judge found a factual error.

## Not established

- One writing run and one review run per arm. Each arm is a single sample.
- On the held-out draft the skill arms led the unguided arm by one to two
  points on the mean over three rounds, and no judge scored a skill arm below
  it (one tie); on the development draft the lead was one to four points. Each
  gap is close to judge noise on its own.
- Successive versions on the same draft (v0.3.0, v0.4.1, v0.4.2) are within
  judge noise of each other. More rounds on this draft are unlikely to
  separate them.
- Both test drafts come from one study and one set of evidence files.
- The criteria in the judge's rubric overlap with the skill's own criteria.
  Judges did not see the skill, but the skill's author saw the judges' reasons
  between rounds.
