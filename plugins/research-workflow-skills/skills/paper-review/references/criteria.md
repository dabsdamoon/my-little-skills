# Review criteria

Three lenses, each read as a separate pass. Every item names what to look at
and what counts as a finding. The tag in brackets says where the criterion
comes from: `G` grounded-paper-writing (its reporting gates), `S`
scholar-ml-paper-writing (claim ledger gate, structure and technique notes,
quality rubric), `O` orchestra-ml-paper-writing (reviewer guidelines and
conference checklists), `W` the writing guide all three share.

The running example is a hypothetical speech paper: FrameSkip decodes every
second frame and is compared with full decoding on six test sets.

## Contents

- [Lens 1: Evidence](#lens-1-evidence)
- [Lens 2: Reader](#lens-2-reader)
- [Lens 3: Referee](#lens-3-referee)

## Lens 1: Evidence

Does each statement in the paper follow from the study's own artifacts? Skip
items E1 and E2's artifact lookup when no artifacts are available, and say so
under "Not checked".

**E1. Numbers trace to artifacts.** [G, S] For every number in the abstract,
the tables, Results, Discussion, and Conclusion, find the artifact that holds
it. Record the manuscript value, its denominator, and the source location in
the number audit. A different value in the artifact is a blocker. A value you
cannot find is `unverifiable`, which is a question for the author and not an
error. Check statements about what was done the same way (which prompt, which
settings, which data, what changed between two conditions) against manifests,
configurations, and logs; a description the artifacts contradict is a blocker.

**E2. Numbers agree with each other.** [G] Table rows add up to their stated
totals. Percentages match their counts. The same quantity has the same value
in the abstract, the text, and the tables. A denominator is shown where a
count first appears and again wherever it changes.

**E3. Wording matches the kind of evidence.** [S, G] Classify the support for
each contribution, result, and conclusion sentence: a count over items, one
case, a plan or hypothesis, or a cited paper. Findings: a frequency word
(often, most, seldom) with no count beside it; plural wording for one case; a
causal verb (causes, leads to, because of) where the design has no contrast;
"improves" for an outcome that was not measured; a planned analysis written as
a result; motivation from related work used as evidence for the paper's own
result.

**E4. The headline phenomenon is counted.** [G] Take the phenomenon named by
the title, the first sentence of the abstract, or the opening example. Results
should give its count and denominator. If the support is individual cases,
every sentence about it should give the number of cases and Limitations should
say it was not counted. Check whether the measurement categories can
distinguish the phenomenon at all; if no category covers it, Methods should say
so.

**E5. Every measure has its procedure.** [G] For each measure that produces a
reported number or label, Methods says who or what judged, against which
reference, with which categories, and what counts as a pass. Secondary
measures reported in one sentence are included. A result appears in Results
before Discussion or Conclusion uses it. Categories or codes that Methods
defines have their counts in Results, in a table of their own when there are
more than three.

**E6. Provenance is stated.** [G, O] Methods says who or what created each
reference standard and each judgment, what they could see when they made it,
and whether anyone checked it. A language model used as a judge or as a step
of the method is named with its version, prompt, and settings. Human judgments
come with annotator details and an agreement figure. When one of these is
missing, look in the artifacts. If the fact is there, the fix adds it. If it is
not there, the fix is a plain sentence that states the gap as a limitation, and
the fact goes on the author-input list.

**E7. Attribution has a contrast.** [G] Where a paragraph places an outcome
beside a defect in one component (a stage, an input, a module), look up what
the conditions without that component did on the same items. If they show the
same outcome, the paragraph should say so and should not attribute the outcome
to the component.

**E8. Comparisons are read at the strength the design allows.** [O, S] Note
the number of runs per condition, any variance estimate, how items were
selected, and whether development items are reused for evaluation. Findings: a
difference between conditions presented as a ranking when there is one run and
no variance; items chosen by the authors described as a sample; a change tuned
on the evaluation items reported as a test of that change; a pooled total
quoted without the strata in which the order of conditions reverses. Headings
and contribution sentences are claims and get the same reading.

**E9. Citations are real and consistent.** [W, O] Findings: a placeholder
citation left in the text; a claim about prior work with no citation; the same
work cited with different years or author spellings. Verify entries with a
search tool when one is available and the requester has not ruled out outside
lookups; otherwise list them under "Not checked".

**E10. Rival explanations are named.** [O, G] For each headline result, list
what differs between the compared conditions besides the factor the paper
names: prompts, settings, how failures were handled, who or what scored them
and in which pass, whether the scorer knew the condition, whether one
condition was tuned on the evaluation items. Then list what in the task setup
could produce the errors by itself (an input cut short, a format the model was
never shown, a rule that discards valid outputs). Each rival that the paper
does not name goes in the rival explanations table with the sentence that
names it and, where it can be told, the direction of its effect.

**E11. Planned analyses are reported.** [O] When a protocol or analysis plan
is among the artifacts, each analysis it promises is in the paper or its
absence is explained. When some items are unavailable for some conditions,
the paper also gives the comparison on the items available to all of them,
for every comparison it draws, an external baseline included.

**E12. Quoted examples agree with their labels.** [S] Where the paper quotes
an output and says how it was scored, read the quote as a reader would. If the
score looks doubtful on its face (a note that says "offer" scored as a correct
record of a plan), the paper should give the rule that produced the score, or
the example invites doubt about every other judgment.

## Lens 2: Reader

Can a tired reader in the field follow the paper in the order referees read
it: title, abstract, introduction, figures and tables, then the rest?

**R1. The contribution fits in one sentence.** [W] Write it yourself from the
abstract and introduction alone. It is a finding if you cannot, or if the
sentence only names a topic ("we study X"). By the end of the introduction the
reader should know what is claimed, what evidence supports it, and why it
matters.

**R2. The abstract carries the argument.** [W, G] It says what was achieved,
why that is hard or important, how it was done, what the evidence is, and the
most telling number. The first sentence could not open any other paper. The
first result is the comparison the Discussion defends. The closing claim rests
on a contrast that the abstract itself gives as numbers ("latency fell on all
6 test sets, and accuracy held on 5 of them"). With more than three
conditions, a range can stand in for values the argument treats alike, but
the abstract names any condition a reader will ask about and gives its value:
the best one, the baseline, and one whose result carries a caveat (tuned on
the evaluation items). If the plain baseline matched or beat the elaborate
conditions, the abstract says so, with the scope in which that holds. Check
the abstract against the pattern you wrote from the main results table.
A replacement abstract you propose holds about 200 words (or the venue's
limit, if lower) and about 15 numbers, design sizes included: the headline
result with its scope, and the one caveat that result depends on. Every other
number goes to Results. Count both before you propose it.

**R3. The introduction states the contributions where a skimmer finds them.**
[W, S] Two to four specific, falsifiable contributions appear as a list or as
sentences that are equally easy to find. The introduction stays within about
a page and a half, and Methods begins by page two or three.

**R4. The design is shown before the first table.** [G, W] One named item from
the data is walked through the design (what each condition received, what the
reference says). A design with a time axis, a pipeline, or more than two
conditions also has a figure or schematic of it, placed before the results; a
table of conditions complements the figure and does not replace it. A reader
who looks only at the first figure and its caption should understand the
comparison.

**R5. Tables and figures stand alone.** [S, W] Each is cited in the text before
it appears, and they are cited in numerical order. Its caption says what is shown, the denominators, and how to read
it. A table answers one question and has at most eight columns. Two tables do
not sit next to each other with no text between them. The row or column the
argument depends on is easy to find, and every total the text quotes can be
read off a table. A paragraph that carries more than about five numbers is a
table waiting to be made.

**R6. Results are organised by claim.** [W, S] Each subsection says which claim
it tests. The result the paper depends on most comes first, with exact numbers
and the comparison beside it.

**R7. Limitations are in one place and weighed.** [S, O] There is a dedicated
section. The heaviest threat to the main claim is in it and comes first. Each
limitation says what it does to the claim. Limitations and future work are
separate. A limitation mentioned only in Methods or scattered through the
Discussion is a finding. An honest limitation is never a finding in itself.

**R8. The conclusion claims no more than Results.** [W] Every statement in the
Conclusion matches a result reported earlier. No new result appears there.

**R9. Terms are stable.** [W] One term per concept, defined at first use.
Condition names are identical in the text, the tables, and the figures, and
conditions are called by name, never by position ("the second and third
configurations").

**R10. Recurring sentence problems.** [W] Look for patterns that repeat:
subject and verb far apart, the important words buried mid-sentence, "this" or
"it" with no noun, nominalisations, fillers, hedges, intensifiers, promotional
words. Report a pattern once, with two or three quoted instances. Do not list
every instance.

**R11. The paper speaks about the study.** [G] Findings: bracketed notes,
TODOs, or placeholders left in the text; sentences about the project's working
files ("the manifest lists", "the records do not establish") where a statement
about the study belongs.

**R12. The rendered pages are clean.** [O] When a PDF is available, read it
page by page. Findings: text, code, or identifiers running past the margin; a
table split across pages; a caption on a different page from its table or
figure; a heading stranded at the foot of a page; overlapping table headers.

## Lens 3: Referee

What would a referee at the target venue write, and does the paper already
answer it? Judge the paper as written. When evidence for a claim is missing,
the finding asks for the claim to narrow; it asks for a new experiment only
when the paper's central claim cannot stand without it.

**V1. Soundness.** [O] Claims are supported by controlled comparisons.
Baselines are appropriate and compared fairly: same model, same settings, and
the same inputs wherever the design says they are shared. Differences in
treatment between conditions (a condition scored unmasked, a baseline run with
its own settings) are stated where the comparison is made.

**V2. Reproducibility.** [O, S] An expert could repeat the study from the
paper: data and how items were selected, splits, model and version, decoding
settings or hyperparameters, prompts, number of runs and seeds, compute, and a
statement of where code, data, and outputs can be obtained. Each item gets a
row in the report's Reproducibility table: in the paper, in the artifacts only
(the fix puts it in an appendix: prompts verbatim, the item list one row per
item), or nowhere (Needs `author`, with a gap sentence until answered).

**V3. Significance.** [O] The paper says why the community should care and
what a reader can do with the result. A narrow setting is acknowledged along
with the reason the result is still worth having.

**V4. Originality.** [O, S] The paper says what is new against the closest
prior work. Related work is grouped by approach and contrasted with this
paper, not listed paper by paper. New insight from evaluating existing methods
counts as original.

**V5. Venue requirements.** [O] When the target venue is known, check its
required sections and declarations: limitations, broader impact or ethics,
disclosure of language-model use, the reproducibility or paper checklist, page
limit, anonymisation, licences for datasets and models, and human-subjects
approval. When the venue is not known, write "venue not given" under "Not
checked".

**V6. The three objections.** [O, S] Write the three questions a referee is
most likely to raise (weak or unfair baselines, missing variance, unsupported
claims, unclear novelty, narrow evaluation are the usual ones). For each, note
whether the paper already answers it and where.
