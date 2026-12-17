# my-little-skills

A curated Agent Skills and plugin marketplace for Codex/OpenAI, Claude Code, Claude, and Cowork. It bundles [Anthropic's official skills](https://github.com/anthropics/skills) with custom-built skills for developer workflows, document processing, design, workspace operations, and project-specific automation.

## Quick Start

### Claude Code

Register this marketplace:
```
/plugin marketplace add dabsdamoon/my-little-skills
```

Browse and install plugins:
```
/plugin
```
Then go to the **Discover** tab, or install directly:
```
/plugin install <plugin-name>@my-little-skills
```

For the Notion dashboard skill:

```text
/plugin install notion-workspace-skills@my-little-skills
```

### Codex

Connect the GitHub marketplace and install a plugin once for the current user:

```bash
codex plugin marketplace add dabsdamoon/my-little-skills --ref main
codex plugin add developer-workflow-skills@my-little-skills
```

Install the Notion dashboard plugin with:

```bash
codex plugin add notion-workspace-skills@my-little-skills
```

The installed plugin is available in every repository opened by that user. Codex stores plugin configuration and cache data under `CODEX_HOME`, which defaults to `~/.codex`; installation is not shared automatically with other operating-system accounts.

### Claude and Cowork

The canonical standalone Agent Skill lives at `skills/notion-dashboard-builder`. Package it for upload/import with:

```bash
cd skills/skill-creator
uv run --with pyyaml python -m scripts.package_skill ../notion-dashboard-builder ../..
```

Upload the resulting `notion-dashboard-builder.skill` and connect an authorized Notion integration separately. The skill contains workflow instructions, not Notion credentials.

#### `pr-creator` installation

`pr-creator` is distributed only as
`developer-workflow-skills:pr-creator`. Install
`developer-workflow-skills@my-little-skills` rather than maintaining a
standalone plugin or a manual copy under `~/.codex/skills`.

Remove the retired standalone plugin before refreshing the canonical plugin:

```bash
codex plugin remove pr-creator@my-little-skills
codex plugin marketplace upgrade my-little-skills
```

Claude Code users should uninstall the retired plugin at the scope where it
was installed, then refresh the marketplace and canonical plugin:

```bash
claude plugin uninstall pr-creator@my-little-skills --scope local -y
claude plugin marketplace update my-little-skills
claude plugin update developer-workflow-skills@my-little-skills --scope user
```

#### `humanize-korean` installation

`humanize-korean` belongs to the `writing-skills` plugin and must be installed
explicitly before Codex or Claude Code can load it. Installing
`developer-workflow-skills` alone is not sufficient, even though
`generate-git-work-report` uses `humanize-korean` for Korean report narrative.

For Codex:

```bash
codex plugin add writing-skills@my-little-skills
```

For Claude Code:

```text
/plugin install writing-skills@my-little-skills
```

Adding or upgrading the marketplace only refreshes the available plugin
catalog and updates plugins that are already installed; it does not
automatically install newly published plugins. Start a new session if
`writing-skills:humanize-korean` does not appear immediately after
installation.

#### `layered-character-production` installation

For Project MagicGirlSquad's character animation harness and the `image designers`
workflow, install `character-production-skills@my-little-skills` after this plugin
is available on the marketplace's tracked branch:

```bash
codex plugin marketplace upgrade my-little-skills
codex plugin add character-production-skills@my-little-skills
```

Claude Code users can install the same plugin with
`/plugin install character-production-skills@my-little-skills`.

The canonical standalone skill is at `skills/layered-character-production`; its
complete directory includes references, UI metadata, and license notices. It can
also be installed directly into the user's Codex skills directory for branch
preview before a marketplace release. Use either that standalone installation or
the plugin distribution to avoid duplicate skill entries.

Invoke `$layered-character-production` in the game chat and retain that chat's
current task. If skill discovery has not refreshed in an existing turn, explicitly
read the installed `layered-character-production/SKILL.md` and its relevant
references. The skill resolves the active game checkout from project evidence,
which is useful when the chat itself starts in an image folder.

The separately installable upstream skills are optional broader references:

```bash
npx skills add calesthio/generative-media-skills --skill character-design-continuity --agent codex --global
npx skills add calesthio/generative-media-skills --skill 2d-character-rig-animation --agent codex --global
```

The adapter includes the necessary project guidance without requiring those
skills, Spine, or Live2D. It uses the existing image-generation tools and game
harness; it does not include character artwork or modify game files on install.
See its [source and scope notes](skills/layered-character-production/references/sources.md)
for the upstream revision and the inspected project contracts.

Run the shared update primitive at any time:

```bash
codex plugin marketplace upgrade my-little-skills
```

This refreshes the Git-backed marketplace and its installed plugins. The platform adapters below schedule this same command; they do not edit application repositories.

## Automatic Codex Updates

Clone this repository on each machine where updates should be scheduled, connect the marketplace as shown above, and run the adapter for that operating system. Each adapter captures the current `codex` executable and `CODEX_HOME`, runs once at login or user-manager startup, and checks daily afterward.

### Windows

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\install-codex-marketplace-updater.ps1 -RunNow
```

This installs the per-user Task Scheduler task `Codex-MyLittleSkills-Upgrade`. To target a non-default profile, pass `-CodexHome C:\path\to\codex-home`. To remove it:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\uninstall-codex-marketplace-updater.ps1
```

### macOS

```bash
sh scripts/install-codex-marketplace-updater.sh --run-now
```

This installs `~/Library/LaunchAgents/com.dabsdamoon.codex-my-little-skills-upgrade.plist`. A LaunchAgent runs for the signed-in user. For an unattended macOS service account, provision an equivalent LaunchDaemon through the machine's administration tooling.

### Linux

```bash
sh scripts/install-codex-marketplace-updater.sh --run-now
```

This installs and enables the systemd user timer `codex-my-little-skills-upgrade.timer`. On a headless server, run the installer as the account that owns the Codex installation and keep that user's systemd manager active:

```bash
sudo loginctl enable-linger <service-account>
```

For macOS or Linux with a non-default profile, pass `--codex-home /path/to/codex-home`. Remove either POSIX adapter with:

```bash
sh scripts/uninstall-codex-marketplace-updater.sh
```

The updater logs to `$CODEX_HOME/log/marketplace-updates.log` and keeps one rotated backup. Push plugin changes to the tracked branch and keep the version and core metadata aligned across both plugin manifests. New Codex sessions load the refreshed plugin; restart Codex if an update is not detected in an existing session.

## Plugins

| Plugin | Skills | Description |
|--------|--------|-------------|
| **document-skills** | xlsx, docx, pptx, pdf | Create, read, edit spreadsheets, Word docs, presentations, and PDFs |
| **design-skills** | frontend-design, algorithmic-art, canvas-design, brand-guidelines, theme-factory, slack-gif-creator, web-artifacts-builder, visual-explainer | Frontend UI, visual explanations and diagrams, generative art, visual design, and brand styling |
| **character-production-skills** | layered-character-production | Project MagicGirlSquad character continuity, layered rigs, costume damage, expressions, and playable review |
| **developer-workflow-skills** | dual-track-tdd, dual-track-pr-creator, pr-creator, dual-track-checklist-verifier, procedure-checklist, setup-release-pipeline, deploy-check, webapp-testing, refactoring-resistant-tests, generate-git-work-report, docker-ram-checker, database-migrations, mcp-builder, prompt-optimizer, subagent-creator, debugging-retrospective, gcloud-direnv-setup | Evidence-driven product discovery, TDD delivery, track-aware PR docs, procedure checklists, release pipelines, deploy checks, Git-based execution histories, browser testing, refactoring-resistant testing, Docker memory checks, debugging postmortems, and more |
| **analysis-skills** | analytique, building-decision-reports, building-health-evidence-reports, selecting-video-shorts | Critical analysis, evidence-backed business decision reports, scenario modeling, health statistics evidence packs, and context-preserving Shorts selection |
| **research-workflow-skills** | model-quality-compare, experiment-loop, experiment-diagnosis, orchestra-ml-paper-writing, scholar-ml-paper-writing, grounded-paper-writing, paper-review | Controlled subscription model comparisons, reproducible experiment iteration and diagnosis, and ML paper writing and review |
| **security-skills** | web-security-checklist | Security review checklist and greppable diff review for Next.js, Supabase, Python, and Go apps |
| **fde-estimation-skills** | capture-customer-outcomes, document-field-discovery, collect-as-built-evidence, define-estimation-policy, reconcile-scope-delta, generate-estimate-package | Interactive, evidence-backed FDE discovery, reviewed staffing, seniority, rate, scope, and effort reconciliation, budgetary estimates, and basis-of-estimate reports |
| **writing-skills** | doc-coauthoring, internal-comms, skill-creator, system-prompt-creator, humanize-korean, explain-simply | Documentation workflows, internal comms, skill/prompt authoring, Korean AI-text humanizing, decoding jargon-heavy work summaries |
| **resume-skills** | resume-formatter, resume-translator, resume-project-summary | Resume formatting, EN/JP/KR/CN translation, portfolio summaries from codebases |
| **config-skills** | claude-config-migrator, agent-setup-sync, update-notes, update-houmy-notes | Migrate Claude Code config between repos, keep Claude Code and Codex skills identical across machines, write update notes |
| **llm-wiki-skills** | make-llm-wiki-raw, wikify-raw | Capture raw LLM-Wiki sources and turn them into linked Obsidian wiki pages |
| **houmy-skills** | houmlike-design, houm-refactoring | Houm brand and UI design system, operational-document typography and systematic codebase refactoring |
| **notion-workspace-skills** | notion-dashboard-builder | Create root-owned Notion databases and organize safe migrations, timelines, boards, approvals, and role-aware views |
| **academy-guide** | academy-guide | Recommends Claude Academy courses, tutorials, and use cases when users ask how to use Claude |
| **discernment-nudge** | discernment-nudge | Appends two or three follow-up questions after a substantive answer to help check facts, reasoning, and missing context |
| **translation-skills** | translate-book | Translate entire books (PDF/DOCX/EPUB) into any language using parallel sub-agents |

## Visual explanations

`visual-explainer` turns concepts, system flows, plans, and before/after changes
into HTML figures with short captions. It is bundled in `design-skills` for
Claude Code and Codex. Ask for `$visual-explainer` in Codex or
`/design-skills:visual-explainer` in Claude Code, for example: "Explain how the
spec, implementation, PR, and wiki connect using a diagram."

Canonical source: [skills/visual-explainer](skills/visual-explainer/SKILL.md).
The [upstream record](skills/visual-explainer/UPSTREAM.md) pins v0.16.0 (plus two later commits) and keeps
the original MIT and bundled library notices. Basic rendering needs Node.js;
the optional MCP and export helpers are not enabled by importing the skill.

## Model comparisons

`research-workflow-skills` includes `model-quality-compare`. Ask to compare available
GPT versions on your ChatGPT subscription, or use its Claude single-task workflow.
The default GPT pilot uses four CLI calls with 24 original text cases and objective
grading. It records category scores, repeatability, token usage and wall time, and
produces an HTML report. It never silently switches to API billing.

For implementation, structure and research outcomes, use its
[artifact workflow](skills/model-quality-compare/references/artifact-workflow.md):
independent writable starter copies, actual code/data outputs, frozen executable
checks and separate blinded review. The
[expanded low-effort evaluation](plugins/research-workflow-skills/evals/model-quality-compare/expanded-low/EVALUATION.md)
preserves both models' code, research reports, dataset notices and numerical checks.

The [native-host controls](skills/model-quality-compare/references/native-hosts.md)
also support exact Claude model IDs through Claude.ai subscription login. The
[fresh-session Terra/Sonnet comparison](plugins/research-workflow-skills/evals/model-quality-compare/terra-sonnet-low/EVALUATION.md)
records context exclusions, eight distinct sessions, safe native inventories,
unchanged task hashes, and separate objective versus interpretive results.

Read the [skill](skills/model-quality-compare/SKILL.md),
[metric guide](skills/model-quality-compare/references/metrics.md), and
[GPT 6.1/6.2 pilot evidence](plugins/research-workflow-skills/evals/model-quality-compare/EVALUATION.md).
The pilot reached 100% for both models and cannot establish a general winner.
When a pilot saturates, the bundled 24-case hard suite (math, code tracing,
simulation, logic, grounding and Korean, with a reproducible answer key) gives a
harder text comparison; see the
[Astra 6.2/6.3 medium evaluation](plugins/research-workflow-skills/evals/model-quality-compare/astra-hard-medium/EVALUATION.md).

## Paper writing

`research-workflow-skills` includes three paper-writing skills with distinct
names, so each can be invoked on its own: `$<name>` in Codex,
`/research-workflow-skills:<name>` in Claude Code.

| Skill | Source | Use it for |
|---|---|---|
| `orchestra-ml-paper-writing` | Orchestra Research `ml-paper-writing`, pinned at `773a529` | The original workflow: narrative, venue templates, citation verification, checklists |
| `scholar-ml-paper-writing` | claude-scholar `ml-paper-writing` and `paper-miner`, pinned at `a37613c` | The claude-scholar workflow: claim ledger gate, literature research, and a global writing memory mined from papers |
| `grounded-paper-writing` | Original, built on both | An optional per-paper writing brief, writing patterns anchored to exemplar passages, several introductions compared on one evidence ledger, structure chosen from intent and results, and a claim and citation check script |

The two imported skills change only their names, frontmatter layout, and links
to skills that are not bundled; `scholar-ml-paper-writing` also keeps its mined
memory at `~/.local/share/scholar-ml-paper-writing/` so updates cannot erase
it. Their `UPSTREAM.md` files list every change and the upstream MIT notices;
bundled conference templates keep their own terms. Sources:
[orchestra-ml-paper-writing](skills/orchestra-ml-paper-writing/UPSTREAM.md),
[scholar-ml-paper-writing](skills/scholar-ml-paper-writing/UPSTREAM.md),
[grounded-paper-writing](skills/grounded-paper-writing/SKILL.md).

`paper-review` reviews a draft written with any of them, or by hand. It reads
the paper through three lenses built from those skills (evidence, reader,
referee) and reports ranked findings, each with a location, the evidence, and
a fix the reviser can carry out, plus a number audit and a table of rival
explanations. Source: [paper-review](skills/paper-review/SKILL.md).

## Licensing

Maintainer-authored skills listed in [LICENSING.md](LICENSING.md) are MIT licensed
and include standalone license files. Imported skills and assets retain their
own licenses and attribution. Anthropic's document skills (`docx`, `pdf`,
`pptx`, `xlsx`) are Apache 2.0 upstream.

## What's Included from Upstream

This marketplace tracks [anthropics/skills](https://github.com/anthropics/skills) as an upstream remote. The following skills come directly from Anthropic's official repository:

academy-guide, algorithmic-art, brand-guidelines, canvas-design, claude-api, discernment-nudge, doc-coauthoring, docx, internal-comms, mcp-builder, pdf, pptx, skill-creator, slack-gif-creator, theme-factory, web-artifacts-builder, webapp-testing, xlsx

`frontend-design` is a [local adaptation](skills/frontend-design/NOTICE.md) of Anthropic's skill. It adds scope-aware structural exploration while preserving approved designs for small edits, and derives feedback and functional motion from what users need to understand throughout a flow. It transfers principles from references while choosing composition for the brief, and reviews causal motion through actual playback. The adaptation notice records the reviewed Stageshow source. Its canonical source and published `design-skills` copy stay identical. Run `python3 plugins/design-skills/evals/check_distribution.py` before publishing; the [structural evaluation](plugins/design-skills/evals/frontend-design/EVALUATION.md) and [feedback smoke check](plugins/design-skills/evals/frontend-design/motion-feedback.md) separate synthetic planning observations from visual or user validation. `design-skills` 1.1.2 carries this adaptation for Codex and Claude Code.

`skills/claude-api` stays in the tree for upstream syncs but is not published as a plugin here: plugin names starting with `claude-` are reserved for Anthropic, and Claude Code already bundles its own `claude-api` skill.

To sync with upstream:
```bash
git fetch upstream
git rebase upstream/main
```

## Custom Skills

These skills are original to this marketplace — not available in Anthropic's official repo.

### Character Production (Project MagicGirlSquad)

| Skill | What It Does |
|-------|-------------|
| **layered-character-production** | Combines the existing character animation harness contracts with character continuity and 2D rig guidance: recover runs, preserve prior designs, bind body/costume/face parts, inspect motion and damage states, and deliver a real review artifact. Includes attribution to the adapted upstream skills. |

### Analysis

| Skill | What It Does |
|-------|-------------|
| **analytique** | Critiques ideas, plans, and claims through explicit assumptions and practical reasoning |
| **building-decision-reports** | Turns repository data, research, and business assumptions into decision-ready Markdown reports with calibrated conclusions, reproducible scenario math, and fully labeled SVG charts |
| **building-health-evidence-reports** | Builds quote-safe health evidence packs from verified primary statistics, comparable denominators, time series, and international sources |
| **selecting-video-shorts** | Selects self-contained excerpts from long videos with reliable references, preserved dialogue context, traceable source times, and separate cut and visual review states. Invoke as `analysis-skills:selecting-video-shorts`; canonical standalone source: [skills/selecting-video-shorts](skills/selecting-video-shorts/SKILL.md). |

### Developer Workflow

| Skill | What It Does |
|-------|-------------|
| **dual-track-tdd** | Runs product discovery and test-driven delivery as linked tracks, with explicit evidence, handoff, acceptance, and feedback gates |
| **pr-creator** | Generates PR documentation with blast radius analysis (how many files depend on your changes) and OWASP security scanning of the diff |
| **dual-track-checklist-verifier** | Re-runs a PR's unchecked test-plan items on the current head commit and ticks only what it proved, for any PR or dual-track bodies |
| **procedure-checklist** | Saves agreed steps as a reusable Markdown checklist and records progress while preserving completed steps and result links |
| **setup-release-pipeline** | Sets up an opinionated production-pointer release workflow for branch-tracking hosts: `main` stays latest-code/release-candidate, `production` is the live branch, and `run_deploy.sh` ships explicitly without deploy secrets |
| **deploy-check** | Checks deployment readiness and records a concise deploy report |
| **docker-ram-checker** | Tests Docker container memory usage before deploying to Cloud Run, ECS, or Kubernetes |
| **prompt-optimizer** | Cuts LLM API cost across Claude, OpenAI, and Gemini with cache-friendly prompt structure and token trimming; prompt-quality audits go to `claude-api prompt-audit` |
| **subagent-creator** | Generates repository-specific Claude Code subagents and matching Codex custom agents, after checking the existing roster for duplicates |
| **debugging-retrospective** | Summarizes debugging sessions into educational postmortems with lessons learned |
| **generate-git-work-report** | Produces timestamped external and internal Git work reports from a verifiable evidence snapshot, with conservative Korean narrative editing and reference-matched DOCX/PDF QA |
| **gcloud-direnv-setup** | Configures per-directory GCP credentials with direnv, preferring ADC and impersonation over key files, including commands run by coding agents |
| **refactoring-resistant-tests** | Builds behavior-focused tests that survive internal refactors and use stable observable boundaries |
| **database-migrations** | Writes Postgres and Supabase migrations that keep production serving: lock timeouts, concurrent indexes, safe NOT NULL, expand-contract, batched backfills. ([source: affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code), corrected; see NOTICE.md) |

### Security

| Skill | What It Does |
|-------|-------------|
| **web-security-checklist** | Reviews a branch for secrets handling (Secret Manager), SQL injection, Supabase RLS and server-side auth, CSP nonces, CSRF, cookies, uploads, and rate limits, starting from greppable checks. ([source: affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code) security-review, corrected; see NOTICE.md) |

### FDE Estimation

| Skill | What It Does |
|-------|-------------|
| **capture-customer-outcomes** | Preserves the customer's original outcomes, explicit scope, assumptions, constraints, and approval baseline |
| **document-field-discovery** | Separates field observations, FDE inferences, solution decisions, and customer validation |
| **collect-as-built-evidence** | Builds a read-only implementation evidence record from Git and delivery artifacts without treating commits as hours |
| **define-estimation-policy** | Defines dated rates, cost composition, tax, uncertainty, and validity rules |
| **reconcile-scope-delta** | Maps baseline, discovery, and implementation evidence into independent commercial scenarios |
| **generate-estimate-package** | Produces and verifies a budgetary estimate, basis of estimate, and optional change or remaining-work documents from one calculation |

### Writing

| Skill | What It Does |
|-------|-------------|
| **humanize-korean** | Rewrites Korean AI-generated text to sound natural while preserving facts, claims, names, numbers, and quoted text |
| **doc-coauthoring** | Helps co-author structured documentation with the user |
| **internal-comms** | Drafts and refines internal communications |
| **system-prompt-creator** | Guides production-grade system prompt creation |
| **skill-creator** | Helps create and update reusable agent skills |
| **explain-simply** | Decodes a finished work summary, PR, or research result for the person who owns its consequences: ranks changes by blast radius, separates what needs a decision from what is FYI, verifies destructive items against the diff, and refuses to turn "tests pass" into a safety verdict. ([source: yash2002vardhan/explain-simply](https://github.com/yash2002vardhan/explain-simply)) |

### Translation

| Skill | What It Does |
|-------|-------------|
| **translate-book** | Translates entire books (PDF/DOCX/EPUB) into any language using 8 parallel sub-agents with SHA-256 manifest validation. Outputs HTML, DOCX, EPUB, PDF. Requires Calibre + Pandoc. ([source: deusyu/translate-book](https://github.com/deusyu/translate-book)) |

### Resume & Career (Work in Progress)

> These skills are still being curated and may not work reliably yet.

| Skill | What It Does |
|-------|-------------|
| **resume-formatter** | Reformats resumes to match specific company templates while preserving content |
| **resume-translator** | Translates resumes between English and Japanese, Korean, or Chinese (.docx) |
| **resume-project-summary** | Generates portfolio-ready project summaries from codebases for resumes |

### Configuration & Ops

| Skill | What It Does |
|-------|-------------|
| **claude-config-migrator** | Transfers Claude Code config (rules, skills, hooks, MCP) between repositories |
| **agent-setup-sync** | Records which skills and plugins Claude Code and Codex load in a dotfiles baseline and applies it on any machine with `agent-sync` |
| **system-prompt-creator** | Guides creation of production system prompts following OpenAI, Anthropic, Google, and OWASP best practices |
| **update-notes** | Writes concise release/update notes for projects |

### LLM Wiki

| Skill | What It Does |
|-------|-------------|
| **make-llm-wiki-raw** | Creates raw source notes in `~/LLM-Wiki/LLM-Wiki/raw/inbox` from URLs, files, pasted text, or project artifacts |
| **wikify-raw** | Ingests raw LLM-Wiki sources into `wiki/sources`, `wiki/entities`, `wiki/concepts`, `wiki/syntheses`, `wiki/index.md`, and `wiki/log.md` |

### Notion Workspace

| Skill | What It Does |
|-------|-------------|
| **notion-dashboard-builder** | Creates real databases directly under a requested Notion root page, migrates records safely, adds timeline/board/approval views, and verifies ownership, counts, relations, and filtered visibility |

### Houmy (Project-Specific)

| Skill | What It Does |
|-------|-------------|
| **houmlike-design** | Houm design system: tokens with measured contrast, Korean-first typography, WCAG 2.2 / KWCAG 2.2 floor, React + Tailwind v4 scaffolding |
| **houm-refactoring** | Systematic refactoring for Houmy's Python/FastAPI + React/Vite codebase — replaces implicit/magic patterns with explicit, grep-able code |
| **update-houmy-notes** | Writes update notes specific to the Houmy repository |

## Repository Structure

```
.claude-plugin/
  marketplace.json          # Marketplace registry
plugins/
  document-skills/          # Plugin manifests and skills/
  design-skills/
  character-production-skills/
  analysis-skills/
  developer-workflow-skills/
  fde-estimation-skills/
  writing-skills/
  resume-skills/
  config-skills/
  llm-wiki-skills/
  houmy-skills/
  notion-workspace-skills/
skills/                     # Source skills (copied into plugins)
spec/                       # Agent Skills specification
template/                   # Skill template for creating new skills
scripts/                    # Cross-platform Codex marketplace updater adapters
```

## Creating a New Skill

Each skill is a folder with a `SKILL.md`:

```markdown
---
name: my-skill
description: "When and how to trigger this skill"
---

# Instructions for Claude here...
```

To bundle skills into a dual-compatible plugin, create `plugins/<name>/.codex-plugin/plugin.json` and `plugins/<name>/.claude-plugin/plugin.json`, then add the plugin to `.claude-plugin/marketplace.json`. Keep their versions and core metadata aligned; the Codex manifest can additionally contain its required `interface` metadata.

## Links

- [Agent Skills standard](https://agentskills.io)
- [Skills documentation](https://code.claude.com/docs/en/skills)
- [Plugins documentation](https://code.claude.com/docs/en/plugins)
- [Codex plugin documentation](https://learn.chatgpt.com/docs/build-plugins)
- [Upstream: anthropics/skills](https://github.com/anthropics/skills)

## Product context harness

`product-context-skills` provides an offline CLI for product evidence, evolving
decisions and open questions, plus an optional local MCP bridge for subscription-host
OpenWiki maintenance. It preserves existing document layouts. The current Claude
Code/Codex session writes wiki pages; the bridge manages the queue and evidence
without another model provider, scheduled API generation or API-key fallback.
An opt-in PR workflow can automatically maintain the wiki using Claude subscription
OAuth, including for PRs authored with Codex. It skips unchanged evidence and
requires a per-repository source profile and OAuth secret.

See [installation, CLI usage and HoumDesk pilot](plugins/product-context-skills/README.md).
