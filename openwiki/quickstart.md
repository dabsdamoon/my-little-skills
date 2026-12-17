---
type: guide
title: Quickstart
description: What my-little-skills provides and how the product-context wiki workflow operates
tags: [product, skills, product-context]
verified:
  - by: openwiki/0.9.0
    at: 2026-12-17T04:26:55.187Z
sources:
  - id: openwiki-source-e806ba82c1dc93b631154825
    resource: repo://plugins/product-context-skills/README.md
  - id: openwiki-source-fd49ad29aac347a418f0fbc2
    resource: repo://plugins/research-workflow-skills/evals/model-quality-compare/astra-hard-medium/EVALUATION.md
  - id: openwiki-source-23775c3de52f3ab95a13cb8b
    resource: repo://README.md
  - id: openwiki-source-c87c4e30f5eeda8e37e46ef4
    resource: repo://skills/model-quality-compare/SKILL.md
  - id: openwiki-source-f281d8132c7b47b7d987a87c
    resource: repo://skills/product-context/references/subscription-wiki.md
  - id: openwiki-source-901fc0d98522e338a3c22bbb
    resource: repo://skills/product-context/SKILL.md
generated: { by: "claude-code", at: "2026-12-17T04:26:55.187Z" }
---

# Quickstart

## What this repository is

my-little-skills is a curated Agent Skills and plugin marketplace for Codex/OpenAI, Claude Code, Claude and Cowork. It bundles Anthropic's upstream skills with custom skills for developer workflow, analysis, security, writing, design and other domains.

## Install

- Claude Code: `/plugin marketplace add dabsdamoon/my-little-skills`, then `/plugin install <plugin-name>@my-little-skills`.
- Codex: `codex plugin marketplace add dabsdamoon/my-little-skills --ref main`, then `codex plugin add <plugin>@my-little-skills`.
- `pr-creator` is distributed only through `developer-workflow-skills`; `humanize-korean` requires explicitly installing `writing-skills`.

## Visual explainer and licensing

- `visual-explainer` is bundled in `design-skills` for Claude Code and Codex. It turns concepts, flows, plans and changes into HTML figures; invoke `/design-skills:visual-explainer` in Claude Code or `$visual-explainer` in Codex. Its upstream record pins v0.16.0 (plus two later commits) and keeps the original MIT and bundled library notices. Basic rendering needs Node.js; the optional MCP and export helpers are not enabled by importing the skill.
- The marketplace tracks anthropics/skills as an upstream remote. `skills/claude-api` stays in the tree for upstream syncs but is not published as a plugin, because plugin names starting with `claude-` are reserved for Anthropic. `frontend-design` is a local adaptation of Anthropic's skill, documented in its NOTICE.md.
- Maintainer-authored skills listed in `LICENSING.md` are MIT licensed with standalone license files. Imported skills and assets keep their own licenses and attribution.

## Procedure checklists and model comparisons

- `procedure-checklist` is listed in `developer-workflow-skills`. It saves agreed steps as a reusable Markdown checklist and records progress while preserving completed steps and result links.
- `research-workflow-skills` includes `model-quality-compare`. Its default GPT pilot uses four CLI calls with 24 original text cases and objective grading, and never silently switches to API billing. The pilot reached 100% for both models and cannot establish a general winner.
- When a pilot saturates, the bundled hard suite (`assets/hard-text-v1.json`) is run as a new experiment by adding `--suite <skill-dir>/assets/hard-text-v1.json` to `plan`. It has 24 cases (math, code tracing, simulation, logic, grounding and Korean) and a reproducible answer key computed by `scripts/build_hard_text_v1.py`.
- The Astra 6.2/6.3 medium evaluation used it after the pilot hit the ceiling. An independent solver re-derived all 24 answers before any contestant call. In run 2 (three trials each) `gpt-6.2-astra` scored 70/72 and `gpt-6.3-astra` 64/72; 6.3 used about 30% fewer reasoning tokens. In run 1 one 6.3 trial is N/A because the host slept and the CLI process stalled. Both models gave the same wrong answer to one case (M2) that the key's independent implementations confirmed, and results show behavior at `medium` effort, not which model is better at matched compute.
- An artifact workflow covers implementation, structure and research outcomes with independent starter copies, frozen executable checks and separate blinded review. Evidence is kept for an expanded low-effort evaluation and a fresh-session Terra/Sonnet comparison, which also supports exact Claude model IDs via Claude.ai subscription login.

## Paper writing and review

`research-workflow-skills` also lists `orchestra-ml-paper-writing`, `scholar-ml-paper-writing`, `grounded-paper-writing` and `paper-review`. Invoke each by name: `$<name>` in Codex or `/research-workflow-skills:<name>` in Claude Code.

- `orchestra-ml-paper-writing` is imported from Orchestra Research `ml-paper-writing` (pinned at `773a529`): narrative, venue templates, citation verification and checklists.
- `scholar-ml-paper-writing` is imported from claude-scholar `ml-paper-writing` and `paper-miner` (pinned at `a37613c`): a claim ledger gate, literature research and a global writing memory kept at `~/.local/share/scholar-ml-paper-writing/` so updates cannot erase it.
- The two imported skills change only names, frontmatter layout and links to unbundled skills; their `UPSTREAM.md` files list every change and the upstream MIT notices. Bundled conference templates keep their own terms.
- `grounded-paper-writing` is original, built on both. It adds an optional per-paper writing brief, patterns anchored to exemplar passages, introductions compared on one evidence ledger, structure chosen from intent and results, and a claim and citation check script.
- `paper-review` reviews a draft written with any of them or by hand through three lenses (evidence, reader, referee). It reports ranked findings, each with a location, evidence and an actionable fix, plus a number audit and a table of rival explanations.

## Product-context harness

The `product-context` skill provides an offline CLI that checks product evidence (specs, decisions, open questions) for staleness, plus an optional local MCP bridge for subscription-host OpenWiki maintenance.

- Offline commands (`init`, `check`, `prepare`, `record`, `decision`) start no model, network request or background job.
- A `current` result means recorded evidence versions match. It is not release approval or proof of correctness.
- Wiki updates use the current subscription-authenticated host session. There is no API-key fallback or scheduled API generation.
- Lifecycle: `openwiki_begin`, `openwiki_submit_plan`, `openwiki_next_page`, `openwiki_submit_page`, `openwiki_finish`, then `product_context_status` and `product_context_record_review`.
- The default work budget is three pages including quickstart.
- An opt-in PR workflow can maintain the wiki using Claude subscription OAuth.

## Plugin and setup details

- The `product-context-skills` plugin README says it is installable from the my-little-skills marketplace: `/plugin install product-context-skills@my-little-skills` (Claude Code) or `codex plugin add product-context-skills@my-little-skills` (Codex).
- The root `skills/product-context` is the canonical bundle; the plugin's copy is its exact distribution mirror.
- MCP setup is an explicit per-machine step (`setup_subscription_wiki.py --host both`, read-only plan first, then `--install`). It needs Python 3.10+, Node.js 22.22+, npm and subscription logins, and installs a pinned OpenWiki 0.9.0 runtime with npm scripts disabled under `~/.local/share/product-context/<runtime-version>`, where the version comes from `skills/product-context/runtime/package.json`.
- Existing custom workflows are preserved and block generation.

## Product-aware setup and completion report

- `product_setup.py` (`doctor`, `setup`, `oauth`) is the product-aware entry point for PR automation. Its completion report has three separate rows: local installation, this product's PR configuration, and actual PR publication. `complete` requires all three; `unknown` means inspection was unavailable, not that a credential is absent.
- Setup stays incomplete until product configuration and Actions subscription OAuth are provided. A token is issued interactively with `claude setup-token` and supplied through the hidden-input `oauth` command, never pasted into chat. Existing secrets are preserved.
- For a product with the PR workflow, run `doctor` before creating the PR and again with `--pr NUMBER` afterwards. Generating the workflow alone does not activate cloud generation.

## Open questions

No open questions are recorded in the source documents reviewed.
