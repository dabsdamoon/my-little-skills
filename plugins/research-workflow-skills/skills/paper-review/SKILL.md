---
name: paper-review
description: Use when asked to review, critique, audit, or sanity-check a research paper draft or manuscript before revision, submission, or blind review. Triggers include "review this draft", "what would reviewers say", "check the paper against the results", "is this ready to submit", and a request for feedback another agent or the author will revise from. Fits ML/AI conference papers and neighbouring empirical work. To draft or rewrite the paper, use grounded-paper-writing, orchestra-ml-paper-writing, or scholar-ml-paper-writing.
license: MIT
metadata:
  author: dabsdamoon
  version: "0.4.2"
  based-on: "grounded-paper-writing reporting gates; Orchestra-Research/AI-Research-SKILLs@773a529 ml-paper-writing; Galaxy-Dawn/claude-scholar@a37613c ml-paper-writing"
---

# Paper Review

## Overview

A review is good when the paper revised from it is better than the paper
reviewed. The reviser will do what the review says and nothing else, so the
review decides what changes, in what order, and what stays.

**Core principle:** every finding gives a location, the problem, the evidence,
and a fix the reviser can carry out with what already exists. The review ranks
its findings and says what each addition costs the reader.

## What you can check

| Available | Checks it enables |
|---|---|
| Manuscript text | Reader lens, Referee lens, internal consistency of numbers |
| Study artifacts (results files, logs, manifests, notes) | Tracing each number and statement to its source |
| Author's brief or target venue | Intended contribution, audience, venue requirements |
| Rendered PDF | Page layout, tables and figures as the reader sees them |

Read everything that is available. List what was missing under "Not checked";
never guess at it.

## Workflow

1. **Read the way a referee reads, and stop twice to write.** First read
   only the title, abstract, introduction, figures, and tables. Stop and
   write the paper's contribution in one sentence and what a reader would
   believe the paper shows. If you cannot write the contribution sentence,
   that is the first finding. Then read the rest and write a three-sentence
   summary a co-author would accept as fair.
   Last, look at the main results table with the text covered and write the
   pattern a reader would repeat to a colleague, with its scope: where it
   holds and where it reverses ("the plain baseline had the best total, all
   of it from the easy sets; on the hard sets two other conditions did
   better"). The Verdict records whether the abstract says it.
2. **Read `references/criteria.md`.** It holds the checks for the three
   lenses, drawn from three paper-writing skills.
3. **Evidence pass (E1 to E12).** Fill the number audit and the rival
   explanations table as you go. Read the artifacts themselves, not only the
   summaries written about them.
4. **Reader pass (R1 to R12).** Compare what you wrote after the first
   stop in step 1 with what the full paper supports. Read the PDF page by
   page when there is one.
5. **Referee pass (V1 to V6).** Fill the reproducibility table for V2. Write
   the three objections a referee is most likely to raise.
6. **Consolidate.** Merge findings that share a cause. Apply the finding rules
   below. Choose the fix-first list. Fill the report.

## Finding rules

1. **A finding has five parts:** where (section and a short quote), problem,
   evidence (artifact and location, or the criterion it fails), fix, and what
   the fix needs.
2. **"Needs" takes one or more of four values.** `text`: the fix rewrites
   what the paper already says. `evidence: <file>`: the fact is in the
   artifacts. `author: <question>`: the fact is not in the artifacts. `study:
   <what>`: the fix needs new data.
3. **A fix that needs the author or a new study still has a fix for now.**
   Give the sentence that states the gap or narrows the claim, in the authors'
   voice, in the form "We do not report ..." or "We report no ...". A gap
   sentence says what the paper leaves out. It does not assert that something
   never happened ("no human checked the labels") unless an artifact says so.
   The manuscript never receives a placeholder, a bracketed note, or a guessed
   fact.
4. **A fix is concrete.** For the abstract, a contribution statement, or a
   claim to be narrowed, write the replacement text or the numbers it should
   contain. "Clarify" and "tighten" are not fixes. For a figure, list what
   it shows (the elements, their order, the labels, the caption) so the
   reviser can draw it with whatever tool is at hand.
5. **Replacement text meets the standard you apply to the paper.** Every
   number and every factual clause in a sentence you propose is one you
   traced in the Evidence pass. Where the artifacts are silent, the proposed
   sentence is silent too. A heading, a contribution sentence, or an abstract
   sentence you propose claims no more than the Limitations you propose
   allow: if the paper cannot rank its conditions, your text does not rank
   them. A proposed sentence that cites a table or figure claims only what a
   reader can find there: a result for one item needs its own row in that
   table, or the sentence does not cite it. Re-read each proposed sentence
   against its source before the report goes out.
6. **A removal checks its dependents.** Before a fix deletes a column, a
   sentence, or a definition, search the paper for what cites it or relies on
   it, and say what happens to each.
7. **An addition names its place and its cost.** When a fix adds a table, a
   paragraph, or a list of details, say where it goes (main text, an appendix,
   or the supplement) and what it replaces or shortens. Main text takes an
   addition when a reader needs it to follow the design or when a claim in the
   abstract depends on it. Details that serve reproduction go to an appendix
   or a settings table. Four or more new numbers go in a table, not a
   sentence. A run or condition the paper cannot document stays out of the
   results tables. Count the tables and figures the main text will hold once
   the fixes are in; when a short paper would pass about six, name the ones
   that move to the appendix.
8. **A number you computed is labelled.** When a fix uses a number that no
   artifact states and you derived it from raw records, write "computed by the
   reviewer", the files used, and the rule, so the reviser can recompute it.
   Its Needs value is `evidence: <those files>`.
9. **Severity has three levels.** `blocker`: a number, or a statement about
   what was done, contradicts the artifacts; a claim in the abstract has no
   support; or the text holds placeholders or notes to the author. `major`:
   it weakens a main claim or a reader's grasp of the design. `minor`: local
   and quick.
10. **Rank, then cap.** Number the findings in rank order: blockers first,
   then the others by how much fixing each improves the paper. The fix-first
   list names at most seven findings in the
   order the reviser should do them, which can differ from rank (the abstract
   is rewritten after the numbers it quotes are settled). Blockers and majors
   left over stay in Findings for a later round. Minor findings number at most
   ten; merge or drop the rest. Rows of the rival explanations and
   reproducibility tables sit outside these caps: each costs the paper one
   sentence or one appendix entry, and the reviser applies them all. When a
   finding's fix already contains the change, the row points to that finding.
11. **Fixes do not collide.** Read the fix-first list as one plan. If two fixes
   pull against each other (add every category count; keep tables narrow), say
   which wins and how.

## Report format

Write the report in this order. Keep every heading, and write "none" under a
heading that has nothing.

```markdown
# Review: <paper title>

Reviewed: <manuscript, PDF, artifacts, brief; what was missing>

## The paper in brief
Contribution in one sentence: ...
Summary: <three sentences>

## Verdict
<ready | revise | not ready>. Most needed revision: <one sentence>.
(ready: no blocker and no major. revise: every blocker and major has a fix
the reviser can carry out now, counting a fix that narrows a claim or states a
gap. not ready: some blocker has no such fix until the author answers or new
data exist. When a stated gap concerns something every result depends on, such
as the judge or the reference standard, say here that the author's answer is
needed before submission; the verdict stays revise, because the gap sentence is
the fix for now.)
After reading only the abstract, introduction, figures, and tables, a reader
would believe: <one or two sentences>. The paper supports: <the same, corrected>.
Plainest pattern in the main results table, with its scope: <one or two sentences>. The abstract says it: <yes | no (finding F#)>.

## Fix first
1. F3 <short name>
2. F1 ...
(at most seven, in the order to do them; note any collision and which fix wins)

## Findings
### F1. <short name> [blocker | major | minor] [E4, R2]
- Where: <section>, "<quote>"
- Problem: ...
- Evidence: <artifact:location, or the criterion>
- Fix: <the change, with replacement text or numbers; for an addition, its place and cost>
- Needs: <one or more of> text | evidence: <file> | author: <question> | study: <what>

## Number audit
| Statement in the paper | Value | Source | Status |
|---|---|---|---|
| Abstract: "latency fell on all 6 test sets" | 6/6 | results/latency.csv | match |
| Sec. 5.2: far-field WER 14.1 | 14.1 | not found | unverifiable |
(status: match, mismatch, unverifiable; statements about what was done go in the same table; group cells of one table into one row when all match)

## Rival explanations
| Result | What else could produce it | Named in the paper? | Sentence to add, and where |
|---|---|---|---|
| FrameSkip is faster on all 6 sets | The skipped runs used a newer decoder build | no | Limitations: "The two decoders were built from different revisions, so part of the latency gap may come from the build." |
| Far-field errors are mostly deletions | One annotator labelled them knowing the condition | Sec. 4.3 | none |
(one row per rival for each headline result; a rival that needs more than a sentence becomes a finding)

## Reproducibility (the reviser makes every change in the Fix column)
| Item (V2) | In the paper? | In the artifacts? | Fix |
|---|---|---|---|
| Decoder settings (beam width, skip rate) | beam width only | configs/frameskip.yaml | Appendix B: the config verbatim |
| Test sets and how utterances were chosen | names only | data/manifest.csv | Appendix C: one row per set with its size and selection rule |
| Where code, data, and outputs can be obtained | no | no | Needs author; until then: "We do not report a public location for the code or outputs." |
(one row per V2 item: data and selection, splits, model and version, settings, prompts, runs and seeds, compute, availability)

## Keep
- <what works and must survive revision: a correct table, a careful caveat, a clear paragraph>

## Author input needed
- <a fact only the author can supply and the paper should state> (finding F#; wording to use until answered)

## Referee's three objections
1. <question>: answered in <section> | not answered (finding F#)

## Not checked
- <what the review could not examine and why: a file that was not supplied, no venue given; an item may also appear under "Author input needed">
```

## Common mistakes

| Mistake | Instead |
|---|---|
| Thirty findings, all called major | Rank them; seven go in fix first, the rest wait |
| "Add a table of X" for every gap | Give the place and what it replaces; reproduction details go to an appendix |
| A fix that requires a fact nobody has | The sentence that states the gap, plus an item under "Author input needed" |
| Calling a number wrong because you could not find it | `unverifiable`, with the question for the author |
| Listing every awkward sentence | One finding per recurring pattern, two or three quotes |
| Asking for new experiments the venue would not expect | Ask for the claim to narrow; `study` only when the central claim cannot stand |
| Marking an honest limitation as a weakness | A limitation is a finding only when it is hidden, scattered, or missing |
| No word on what is good | The Keep list, so revision does not break it |
| A replacement sentence that states more than the artifacts do | Trace each clause of your own text before sending it |
| "Drop this column" when a later sentence quotes it | Search for dependents first and say what happens to them |
| Rival explanations squeezed out by the fix-first cap | They have their own table, outside the cap |
| A conditions table offered in place of a design figure | Ask for both when the design has a time axis, a pipeline, or more than two conditions |
| "The baseline was not beaten" as a heading, when the total hides a stratum where it was | State the pattern with its scope, at the strength the Limitations allow |
| A replacement abstract that gives every condition's value and every caveat | The headline with its scope and the caveat it depends on, in about 200 words and 15 numbers (R2) |
| Prompts and the item list left in the artifacts | A reproducibility row each; what the artifacts hold goes to an appendix |
| "(Appendix Table A1)" after a one-item result the table only totals | Add the row to the table, or drop the pointer |
| Editing the manuscript while reviewing | The review is a report; the reviser edits |

## Sources

`NOTICE.md` records which parts of the criteria adapt `grounded-paper-writing`,
Orchestra Research `ml-paper-writing`, and claude-scholar `ml-paper-writing`.
