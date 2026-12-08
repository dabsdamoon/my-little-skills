# Upstream provenance: scholar-ml-paper-writing

- Source: https://github.com/Galaxy-Dawn/claude-scholar
- Revision: `a37613ce49bd3e1fafce05cd47ac804bc9d5d04f` (2026-11-27)
- Imported paths: `skills/ml-paper-writing/` and `agents/paper-miner.md`
- Checked: 2026-12-07
- claude-scholar license: MIT, Copyright (c) 2026 Gaorui Zhang. Its root
  `LICENSE` is copied here byte for byte as `LICENSE`.
- The upstream `ml-paper-writing` skill names Orchestra Research as its author
  and adapts Orchestra Research's `ml-paper-writing`
  (https://github.com/Orchestra-Research/AI-Research-SKILLs, MIT, Copyright (c)
  2025 Claude AI Research Skills Contributors). That notice is kept as
  `LICENSE-orchestra-research`, copied byte for byte from Orchestra Research
  revision `773a52944ba4747a18bd4ae9ade53fff041adcbc`.

## Local changes

`SKILL.md`:

- `name` is `scholar-ml-paper-writing` instead of `ml-paper-writing`, so this
  skill, `orchestra-ml-paper-writing`, and `grounded-paper-writing` can be
  invoked separately in Claude Code and Codex.
- The description adds paper-miner and the two sibling skills.
- `version`, `author`, `tags`, and `dependencies` moved under `metadata`, with
  their values unchanged; `adapted-by` and `upstream` keys were added.
- A distribution note follows the title.
- The paper-miner writing memory moved from the installed skill directory to
  `~/.local/share/scholar-ml-paper-writing/paper-miner-writing-memory.md`.
  Marketplace installs replace the skill directory on update, which would
  erase mined memory; the upstream installer avoided that by preserving the
  file. The new location is shared by Claude Code and Codex. It is created
  from the bundled starter template on first use.
- The Knowledge Base section says where the bundled paper-miner instructions
  are and how to run them in Claude Code and in Codex.

`agents/paper-miner.md` (upstream repository path `agents/paper-miner.md`):

- The three memory paths point to the new memory location, and one sentence
  says to seed it from the starter template.
- It is bundled inside the skill as instructions, not registered as a Claude
  Code plugin agent, so it is available in both Claude Code and Codex.

All other files, including `references/knowledge/` (the starter memory and the
legacy knowledge files) and `templates/`, are byte for byte upstream. The Nature
writing skills and `publication-chart-skill` that the upstream text mentions are
part of claude-scholar and are not bundled. `agents/openai.yaml` is local Codex
display metadata.

## Bundled conference templates

`templates/` holds venue style files, BibTeX styles, examples, and PDFs as
distributed upstream. They keep their own notices and terms, which the MIT
grants above do not replace. Several (`natbib.sty`, `fancyhdr.sty`, and the
`.bst` files of AAAI 2026, ACL, COLM 2025, ICLR 2026, and ICML 2026) state LaTeX
Project Public License terms; venue style files carry their organizers'
notices.

## Updating

`UPSTREAM-FILES.json` lists each imported file's upstream repository, path,
and SHA-256 and the locally modified files. The canonical copy is
`skills/scholar-ml-paper-writing/`; its published mirror is
`plugins/research-workflow-skills/skills/scholar-ml-paper-writing/`. Keep both
identical, compare future imports against the revision above, and record
changes here. Never ship a mined memory file in this directory; user memory
lives only at the path above.
