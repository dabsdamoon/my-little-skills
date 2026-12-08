# Upstream provenance: orchestra-ml-paper-writing

- Source: https://github.com/Orchestra-Research/AI-Research-SKILLs
- Revision: `773a52944ba4747a18bd4ae9ade53fff041adcbc` (release v1.7.2, 2026-06-15)
- Imported path: `20-ml-paper-writing/ml-paper-writing/`
- Checked: 2026-12-07
- Upstream author: Orchestra Research. Copyright (c) 2025 Claude AI Research
  Skills Contributors.
- License: MIT. The upstream root `LICENSE` is copied here byte for byte.

## Local changes

Only `SKILL.md` differs from upstream:

- `name` is `orchestra-ml-paper-writing` instead of `ml-paper-writing`, so this
  skill, `scholar-ml-paper-writing`, and `grounded-paper-writing` can be
  invoked separately in Claude Code and Codex.
- The description adds one sentence naming the two sibling skills.
- `version`, `author`, `tags`, and `dependencies` moved under `metadata`, the
  Agent Skills frontmatter field for extra keys; their values are unchanged.
  An `upstream` key records this revision.
- A distribution note follows the title.
- Seven links to the sibling `../systems-paper-writing/` skill, which is not
  bundled, point to the pinned upstream directory instead.

`references/` and `templates/` are byte for byte upstream. Links in
`references/checklists.md`, `references/reviewer-guidelines.md`,
`references/sources.md`, and `templates/README.md` that point to
`../../systems-paper-writing/` do not resolve in this distribution; that skill
is at
https://github.com/Orchestra-Research/AI-Research-SKILLs/tree/773a52944ba4747a18bd4ae9ade53fff041adcbc/20-ml-paper-writing/systems-paper-writing.
`agents/openai.yaml` is local Codex display metadata.

## Bundled conference templates

`templates/` holds venue style files, BibTeX styles, examples, and PDFs as
distributed upstream. They keep their own notices and terms, which the MIT
grant above does not replace. Several (`natbib.sty`, `fancyhdr.sty`, and the
`.bst` files of AAAI 2026, ACL, COLM 2025, ICLR 2026, and ICML 2026) state LaTeX
Project Public License terms; venue style files carry their organizers'
notices.

## Updating

`UPSTREAM-FILES.json` lists each imported file's upstream path and SHA-256 and
the locally modified files. The canonical copy is
`skills/orchestra-ml-paper-writing/`; its published mirror is
`plugins/research-workflow-skills/skills/orchestra-ml-paper-writing/`. Keep both
identical, compare future imports against the revision above, and record
changes here.
