---
type: guide
title: Quickstart
description: What my-little-skills provides and how the product-context wiki workflow operates
tags: [product, skills, product-context]
verified:
  - by: openwiki/0.9.0
    at: 2026-12-17T04:10:12.806Z
sources:
  - id: openwiki-source-e806ba82c1dc93b631154825
    resource: repo://plugins/product-context-skills/README.md
  - id: openwiki-source-23775c3de52f3ab95a13cb8b
    resource: repo://README.md
  - id: openwiki-source-f281d8132c7b47b7d987a87c
    resource: repo://skills/product-context/references/subscription-wiki.md
  - id: openwiki-source-901fc0d98522e338a3c22bbb
    resource: repo://skills/product-context/SKILL.md
generated: { by: "claude-code", at: "2026-12-17T04:10:12.806Z" }
---

# Quickstart

## What this repository is

my-little-skills is a curated Agent Skills and plugin marketplace for Codex/OpenAI, Claude Code, Claude and Cowork. It bundles Anthropic's upstream skills with custom skills for developer workflow, analysis, security, writing, design and other domains.

## Install

- Claude Code: `/plugin marketplace add dabsdamoon/my-little-skills`, then `/plugin install <plugin-name>@my-little-skills`.
- Codex: `codex plugin marketplace add dabsdamoon/my-little-skills --ref main`, then `codex plugin add <plugin>@my-little-skills`.
- `pr-creator` is distributed only through `developer-workflow-skills`; `humanize-korean` requires explicitly installing `writing-skills`.

## Visual explainer and licensing

- `visual-explainer` is bundled in `design-skills` for Claude Code and Codex. It turns concepts, flows, plans and changes into HTML figures; invoke `/design-skills:visual-explainer` in Claude Code or `$visual-explainer` in Codex. Its upstream record pins v0.15.0 and keeps the original MIT notices. Basic rendering needs Node.js.
- Maintainer-authored skills listed in `LICENSING.md` are MIT licensed with standalone license files. Imported skills and assets keep their own licenses and attribution.

## Procedure checklists and model comparisons

- `procedure-checklist` is listed in `developer-workflow-skills`. It saves agreed steps as a reusable Markdown checklist and records progress while preserving completed steps and result links.
- `research-workflow-skills` includes `model-quality-compare`. Its default GPT pilot uses four CLI calls with 24 original text cases and objective grading, and never silently switches to API billing. The pilot reached 100% for both models and cannot establish a general winner.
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
