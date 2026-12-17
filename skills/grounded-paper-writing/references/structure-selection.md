# Structure selection

Choose the paper's structure from two inputs: the author's intent (from the
brief, or `[ASSUMED]`) and the result shape (from the ledger). Record both, the
choice, and the rejected alternatives in `structure.md`.

## 1. Classify the result shape

Read only `supported` and `scoped` claims and classify by the headline
claims, the ones the takeaway rests on. A weaker result on one benchmark or
condition that the paper does not study as a regime is an exception inside the
row: record it in `structure.md` and place it as the "Where the weak result
goes" column says. Choose regime split only when the paper can name the regime
and has evidence for each side (more than one benchmark per side, or an
analysis of the cause). Then pick the first row that matches.

| Result shape | Observable in the ledger |
|---|---|
| Uniform gain | The method beats the strongest baseline on the headline metric on every main benchmark, beyond seed variation |
| Cost-for-parity | Accuracy within seed variation of the strongest baseline, with a large cost gain (compute, memory, latency, data, parameters) |
| Regime split | Clear wins in one identifiable regime and losses in another (task type, scale, domain) |
| Finding | The main result is an observation or a negative result about existing methods, not a new method's score |
| Resource | The main contribution is a dataset, benchmark, or tool, and the results show what existing methods fail at |
| Theory | The main result is a theorem or bound, with experiments as a check |

Systems venues (OSDI, NSDI, ASPLOS, SOSP) use the upstream
`systems-paper-writing` skill instead.

## 2. Map shape and intent to a structure

| Result shape | Structure | Introduction arc | Where the weak result goes |
|---|---|---|---|
| Uniform gain | Method paper | Problem, gap in prior approaches, method, gains, scope | Limitations section |
| Cost-for-parity | Efficiency-first | Where the cost goes, why prior savings fall short, method, cost result, parity result with its exceptions | Introduction, beside the parity claim it qualifies |
| Regime split | Trade-off paper | The two regimes, the method, where it wins, where and why it loses | Introduction and a dedicated analysis section |
| Finding | Finding-first | Common belief, the test, the finding, implications | Scope statement in the introduction |
| Resource | Resource paper | Evaluation gap, resource design, what current methods miss | Limitations of coverage |
| Theory | Theory paper | Setting, result statement, intuition, empirical check | Assumptions section |

Intent conflicts:

- The brief wants a stronger framing than the shape allows (for example
  "state of the art" with a regime split): use the structure the shape
  supports, write the conflict and the claims it would need in `structure.md`,
  and ask the author in `verification.md`.
- The brief wants a weaker framing than the shape allows: follow the brief.
- The brief asks for emphasis (efficiency first, accuracy second): keep the
  structure the shape selects and order its claims by that emphasis.
- A weak result that qualifies the headline claim goes in the introduction,
  beside that claim, whatever the brief's emphasis.

## 3. Introduction variant axes

Each variant changes framing or order along one or two axes and keeps the same
claim pool. Name the axes in `intros/comparison.md`.

| Axis | Options |
|---|---|
| Opening | Problem-first (cost or failure), case-first (one named item walked through the design), result-first (headline number in paragraph 1), question-first (the narrower question the paper answers) |
| Claim order | Lead with the brief's emphasis, or lead with the strongest-supported claim |
| Weak-result placement | In the results paragraph, in its own paragraph, or as the scope of the contribution list |
| Prior-work contrast | By approach family, or by the property the method keeps that others give up |
| Contribution list | Bulleted claims, or a closing paragraph |

Pick variants that a reader would judge differently, for example A
problem-first with the weak result in its own paragraph, B result-first with
the weak result scoped in the contribution list, C question-first. Variants
that differ only in wording do not count.
