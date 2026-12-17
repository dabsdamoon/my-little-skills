---
name: grounded-paper-writing
description: Use when drafting or revising a research paper (ML/AI conferences and similar venues) whose claims must trace to the project's own results and verified sources. Triggers include an author-supplied per-paper writing brief, exemplar papers to learn structure from, a request for several introductions compared on the same evidence, choosing the paper's structure from the author's intent and results, and checking evidence and citations before submission or blind review. For the unmodified upstream workflows, use orchestra-ml-paper-writing or scholar-ml-paper-writing.
license: MIT
metadata:
  author: dabsdamoon
  version: "1.0.0"
  based-on: "Orchestra-Research/AI-Research-SKILLs@773a529 ml-paper-writing; Galaxy-Dawn/claude-scholar@a37613c ml-paper-writing and paper-miner"
---

# Grounded Paper Writing

Every sentence that states a result, a contrast with prior work, or a novelty
claim traces to a ledger entry: an artifact in the project or a source whose
metadata and claim were checked. Structure and wording are chosen per paper,
from the author's intent, the shape of the results, and patterns observed in
named exemplar passages.

This skill builds on two upstream skills: the narrative principle, writing
guide, and citation workflow of Orchestra Research's `ml-paper-writing`, and the
claim ledger gate and paper-miner mining dimensions of claude-scholar's
`ml-paper-writing`. It differs in four ways: writing patterns are kept per
paper and anchored to source passages instead of a global memory; several
introductions are written from one ledger and compared; the structure is
selected from intent and results; and a check script gates the draft.

## Paper workspace

Keep all working files in `paper-writing/` beside the manuscript, unless the
brief names another directory. Formats and a worked example are in
`references/workspace-formats.md`.

| File | When | Contents |
|---|---|---|
| `writing-brief.md` | Optional, written by the author; may also sit at the manuscript or repository root | Venue, takeaway, emphasis, must and must-not claims, exemplars |
| `evidence-ledger.md` | Always, before any prose | `E#` evidence records, `M#` measure records, and `C#` claim records |
| `citations.md` | Whenever the paper cites | One row per key: status, sources checked, claim checked |
| `patterns.md` | When exemplars are given | `P#` pattern cards anchored to exemplar passages |
| `structure.md` | Always | Brief or assumptions, result shape, chosen structure, section plan |
| `intros/intro-A.tex` (or `.md`), `intro-B`, ... and `intros/comparison.md` | When writing an introduction | Variants in the manuscript's markup, from the same ledger, and the comparison |
| `verification.md` | Before handing off any draft | Check script output and manual checks |

## Workflow

1. **Brief.** If a writing brief exists (`paper-writing/writing-brief.md`, a
   `writing-brief.md` at the manuscript or repository root, or a file the author
   names), read it first. Its must and must-not lines override every default
   here; cite the brief line in the ledger wherever it narrows a claim. If no
   brief exists, do not stop to ask for one: write an `Assumptions` block at the
   top of `structure.md` with the inferred venue, takeaway, emphasis, and
   exemplar use, each tagged `[ASSUMED]`, and keep going.
2. **Ledger.** Read the project's results, logs, configs, README, and notes,
   then fill `evidence-ledger.md` before writing prose.
   - Each `E#` row records the artifact path and location (file, row, column, or
     line), the exact values, and the setting (data, N, seeds, hardware).
   - Each `C#` row records the allowed wording, the forbidden stronger wording,
     the supporting `E#` or citation keys, and one status: `supported`,
     `scoped` (true only with a stated restriction), `hypothesis`, or
     `excluded`.
   - Plans, pitches, and "we expect" statements are `hypothesis` until an
     artifact supports them. A derived number (ratio, percentage) records its
     arithmetic.
   - Each `M#` row records one thing that produced labels or numbers the paper
     reports (a reference standard, an annotator, a human or model judge, a
     scoring script), plus one row for the release of materials (data, code,
     prompts, judgments). It gives who or what produced it (person and role,
     or model, version, and prompt), the procedure and outcome categories,
     what the producer was shown and what was withheld, who checked it, and
     the artifact that says so. Write `not recorded` in any field the
     artifacts do not state. Never infer it.
3. **Patterns.** If the brief or the author names exemplar papers, write
   `patterns.md`: one card per rhetorical move, each with an anchor (file,
   section or paragraph, and a quote of at most 15 words), the move stated in
   abstract terms, how it applies to this paper's ledger, and what not to
   borrow. Statements an exemplar makes about its own field are not evidence
   for this paper. Keep cards in this paper's workspace; to add patterns to the
   shared global memory, use `scholar-ml-paper-writing`'s paper-miner instead.
4. **Structure.** Classify the result shape from the ledger and choose the
   structure with `references/structure-selection.md`. In `structure.md`,
   record the author intent (brief line or `[ASSUMED]`), the result shape with
   its `C#` ids, the chosen structure, each rejected alternative and why, the
   headline phenomenon with its basis (gate 3 below), and the section order
   with the `C#` ids each section carries. When the brief's intent
   conflicts with the ledger, follow the ledger and record the conflict for the
   author.
5. **Introductions.** Write at least two variants, three by default, from the
   same ledger. Variants differ in framing and order along the axes in
   `references/structure-selection.md`, never in facts: each uses only `C#`
   ids that are `supported` or `scoped`. Write them in the manuscript's markup
   (`intro-A.tex` for a LaTeX paper, `.md` otherwise). Tag every sentence that
   states a result, a comparison, or a property of the method with its `C#`
   (`% C3` in LaTeX, `<!-- C3 -->` in Markdown); a sentence whose only claim
   is about prior work carries a usable citation instead, and a sentence with
   neither stays untagged. Then write `intros/comparison.md` with the table in
   `references/workspace-formats.md`, recommend one variant with reasons tied to
   the brief or assumptions, and leave the choice to the author. When the
   request is for the introduction itself, also place the recommended variant
   in the manuscript and say which variant it is.
6. **Other sections.** Draft them in the order and with the claims set in
   `structure.md`. Writing guidance (narrative, abstract formula, sentence-level
   clarity, figures) is in `references/writing-guide.md`. The reporting gates
   below apply to every section.
7. **Verification.** Run the check script and complete the manual checks below,
   then write `verification.md` before handing off.

## Reporting gates

Each gate has a slot in `structure.md` or `verification.md` (formats in
`references/workspace-formats.md`). Fill every slot before handing off.

1. **Every measure has its procedure.** Each number or label in the abstract
   or Results comes from an `M#`, and Methods describes that `M#`: who or what
   judged, against which reference, with which categories. This includes
   secondary measures reported in one sentence. A result is reported in
   Results before Discussion or Conclusion uses it.
2. **Provenance is stated, and so are its gaps.** Methods says who or what
   created each reference standard and each judgment and whether anyone
   checked them. An availability statement after the Conclusion says where the
   materials can be obtained. For each `not recorded` field, write what the
   artifacts do support, then state the gap in the authors' voice as a fact
   about the paper ("We do not report who labeled the utterances, and no
   second labeling is reported"). Put these sentences in Limitations or at
   the end of the Methods paragraph they belong to, one sentence per gap. The
   paper speaks about the study and never about the project's working files:
   "the records do not establish", "the manifest lists", and "the run
   narratives say" belong in `verification.md`. When two artifacts disagree
   on a detail (two files name different hardware), the paper leaves that
   detail out and the disagreement becomes an open item. Requests to the
   author live in `verification.md`: list each gap there as
   `AUTHOR INPUT NEEDED: <the missing fact>` with the section that states it.
   The manuscript itself contains complete sentences only, with no bracketed
   notes to the author.
3. **The headline phenomenon has a stated basis.** The phenomenon that the
   title, the first sentence of the abstract, or the opening example names
   needs a `C#` with a count and its denominator. When its only support is
   individual cases, every sentence about it gives the number of cases ("in
   one utterance"), plural and frequency wording goes in that claim's
   forbidden column, and Limitations says the phenomenon was not counted.
   When judgments carry outcome categories, Results reports the category
   counts for the headline comparison in a sentence or in a table of their
   own, and Methods says whether any category covers the phenomenon. A table
   answers one question and has at most eight columns; split a wider one. A
   frequency word (often, frequently, seldom, most) stands beside its count.
   The first result in the abstract is the comparison the Discussion defends,
   in the same strata; a pooled figure that the paper tells readers to
   qualify comes after the stratified one. The abstract's closing claim rests
   on a contrast given as numbers in the abstract itself ("latency fell on
   all 6 test sets, and accuracy held on 5 of them"). With more
   than three conditions, the abstract gives the range across conditions and
   that contrast in place of each condition's value.
4. **Attribution needs a contrast.** Before a paragraph places an outcome
   beside a defect in one component (a stage, an input, a module), look up
   what the configurations without that component did on the same items. When
   they show the same outcome, the paragraph says so and does not attribute
   the outcome to the component.
5. **The design is shown on one case before the first table.** The
   Introduction or the first Methods subsection walks one named item from the
   data through the design: what each condition received and what the
   reference says at each point, in a short paragraph or a small table. Use a
   case that Results discusses later. Gate 3 sets how a single case is worded
   (one case, in the singular) and leaves its place in the opening untouched:
   an introduction that opens on one named case and says it is one case has
   low overclaim risk.

## Citations

A citation may support a sentence only when its `citations.md` status is
`verified` (metadata confirmed in two independent sources and the cited claim
found in the source) or `exists-unchecked` (metadata confirmed in at least one
source; use only for general attribution, never for a specific technical
claim). Independent sources are different services: Semantic Scholar,
CrossRef or the DOI record, OpenAlex, arXiv, DBLP, OpenReview, ACL Anthology,
and the publisher or proceedings page. An API record and a BibTeX export from
the same service count as one source. Everything else is
`unverified` and cannot appear in prose: write
`[CITATION NEEDED: <the claim>]` instead and list it in `verification.md`.

- BibTeX comes only from a programmatic export, never from memory or from the
  author's existing `.bib` without a check. When a paper has a published
  version, export from its DOI or proceedings record, not from arXiv, so the
  venue and year are the published ones.
- "Claim found in the source" means the abstract for a general attribution and
  the body (section, table, or theorem) for a specific number, method detail,
  or result. Record where it was found in the `claim checked` column.
- An entry already in the author's `.bib` is unverified until checked.
- No network access means every new citation stays `unverified`. A service
  that rate-limits (HTTP 429) or fails has not been checked: retry it later or
  use another listed source, and never count it.
- A related-work lead without a verified entry is written as a search lead
  (keywords, likely authors, venue) in `citations.md`, not as BibTeX.
- A novelty claim ("first", "remains open", "no prior work") needs the search
  queries, sources, and date recorded in `citations.md`; without them write
  `[NOVELTY UNCHECKED]`.

Lookup commands (send only the cited work's title or authors, never manuscript
text):

```bash
curl -s "https://api.semanticscholar.org/graph/v1/paper/search?query=TITLE+WORDS&fields=title,authors,year,venue,externalIds&limit=5"
curl -s "https://api.crossref.org/works?query.bibliographic=TITLE+WORDS&rows=5"
curl -s "https://api.openalex.org/works?search=TITLE+WORDS&per-page=5"
curl -s "https://dblp.org/search/publ/api?q=TITLE+WORDS&format=json&h=5"
curl -sL -H "Accept: application/x-bibtex" "https://doi.org/DOI"
curl -s "https://arxiv.org/bibtex/ARXIV_ID"
```

Python clients and fallbacks are in `references/citation-workflow.md`.

| Thought | Reality |
|---|---|
| "I'll add candidate BibTeX marked UNVERIFIED for later" | A remembered entry looks verified once pasted. Record a search lead instead. |
| "The author put it in refs.bib, so it exists" | Author bibliographies contain wrong and nonexistent entries. Check it. |
| "It is only cited for background, not for our result" | Background sentences are claims too. Unverified keys never appear in prose. |
| "The exemplar describes prior work this way" | The exemplar's view of its field is not a source. Cite verified work or mark it. |

## Verification

Run the script by its path in this skill's directory (`SKILL_DIR`), with the
paper's files as arguments:

```bash
python3 SKILL_DIR/scripts/check_manuscript.py --manuscript PAPER/intro.tex \
  --bib PAPER/refs.bib --citations PAPER/paper-writing/citations.md \
  --ledger PAPER/paper-writing/evidence-ledger.md --exemplar PAPER/exemplars/*.md
```

ERROR lines (exit 1) are cited keys missing from the bibliography or without a
usable status, and claim tags that are missing from the ledger or are not
`supported` or `scoped`. WARN lines are unresolved markers, ledger rows with a
`not recorded` field, and runs of six or more words shared with an exemplar;
rewrite each shared run unless it is a standard technical term. Then check by
hand and record in `verification.md`:

- every number in the prose equals its `E#` value or recorded arithmetic;
- every tagged sentence stays within the allowed wording of its `C#`, and no
  untagged sentence states a result;
- no brief must-not item appears, and every brief must item is placed;
- the five reporting gates, one filled slot each: the measures table, the
  headline phenomenon and its basis, the attribution table, and the worked
  example;
- the script output, each remaining marker, and the questions for the author.
  Open items are "none" only when the script prints no marker and no
  `not recorded` warning.

## Common mistakes

| Mistake | Fix |
|---|---|
| Prose written before the ledger | Ledger first; prose only cites `C#` ids |
| A plan or "we expect" line stated as a result | Status `hypothesis`; keep it out of prose or label it future work |
| Exemplar structure copied paragraph by paragraph | Choose structure from the result shape; use pattern cards for moves |
| Exemplar wording reused | Pattern cards describe moves abstractly; the script flags shared runs |
| Introduction variants that differ in facts | Same ledger, same claim pool; vary framing and order only |
| Blocking on a missing brief | Record `[ASSUMED]` choices and continue |
| A weak result hidden in the appendix | State it where the structure places limitations, in the introduction when it qualifies the headline |
| A number reported with no account of how it was judged | Add its `M#` and describe the procedure in Methods (gate 1) |
| A judge, annotator, or reference standard left unnamed because the artifacts are silent | `not recorded` in the ledger, "We do not report ..." in the paper, an open item for the author (gate 2) |
| Sentences about "the records", "the manifest", or "the run narratives" in the paper | Authors' voice about the study; file-level findings go to `verification.md` (gate 2) |
| A bracketed note to the author left in the manuscript | A reader takes the draft for unfinished. State the gap as a limitation and keep the request in `verification.md` (gate 2) |
| Category counts added as extra columns of the main table | Give them a sentence or their own table; no table has more than eight columns (gate 3) |
| The abstract leads with a pooled number that the Discussion warns against | Lead with the stratified comparison (gate 3) |
| The abstract lists every condition's count but not the contrast its last sentence needs | Range across conditions plus that one contrast (gate 3) |
| The concrete case first appears in Results because it is "only one case" | Walk it through the design in the Introduction or Methods, worded as one case (gate 5) |
| One striking case carries the title while the prose speaks of it in the plural | Give the number of cases and report the category counts (gate 3) |
| An error described next to an upstream defect when the arm without that stage made the same error | Say so in the same paragraph (gate 4) |

## Bundled resources

- `references/workspace-formats.md`: brief template, ledger, citation log,
  pattern card, structure record, comparison table, verification report.
- `references/structure-selection.md`: result shapes, intent conflicts,
  structures, and introduction variant axes.
- `references/writing-guide.md` and `references/citation-workflow.md`:
  Orchestra Research upstream references, unchanged (MIT; see `NOTICE.md`).
- `scripts/check_manuscript.py`: the mechanical gate (Python 3 standard
  library only); tests in `tests/`.
- Venue LaTeX templates are in the `templates/` directory of
  `orchestra-ml-paper-writing` or `scholar-ml-paper-writing`.
