# Antigravity Elite AI Engineering Harness

[![CI](https://github.com/SamDozer/antigravity-elite-harness/actions/workflows/ci.yml/badge.svg)](https://github.com/SamDozer/antigravity-elite-harness/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Release](https://img.shields.io/badge/Release-v1.8.0-blue.svg)](https://github.com/SamDozer/antigravity-elite-harness/releases)
[![Skills](https://img.shields.io/badge/Modular%20Skills-55%20Passing-brightgreen.svg)](#-55-modular-4-layer-skills-inventory)
[![Context Budget](https://img.shields.io/badge/Core%20Rule-3.12%20KB%20%28%3C1k%20Tokens%29-success.svg)](#-16-operational-rules-rules)

An open-source engineering harness that upgrades **vanilla Google Antigravity** (and AI coding agents like Claude Code, Gemini CLI, Codex, and Cursor) from a single-turn chat assistant into a **deterministic, verifiable, multi-session software & scientific engineering environment**.

---

## 🚀 How This Improves Vanilla Antigravity & AI Agents

Out of the box, vanilla AI coding agents rely on ephemeral chat memory, self-reported "tests should pass" prose, bloated system prompts, and unguarded shell calls. This harness fixes those structural failure modes with deterministic local tooling and progressive disclosure:

| Dimension | Vanilla Antigravity / Default AI Agent | Antigravity Elite Harness |
| :--- | :--- | :--- |
| **Always-On Context Cost** | Bloated monolithic rules burning 10k–30k tokens every turn | Single **`3.12 KB` (< 1k tokens)** default core rule (`rules/global-core.md`); **55 skills** load strictly on demand via 4-layer progressive disclosure |
| **Task Sizing & Planning** | Jumps straight into editing 10+ files or over-plans 1-line fixes | **Diff-sized routing** (`Spike` / `Bounded` ≤ 3 files / `Architectural` > 3 files) + **Elephant-Goldfish** fresh-context subagent design reviews |
| **Repair Loops & Debugging** | Cycles through repetitive patches without moving the real failure | **`break-ai-fix-loops`** enforces a 3-attempt budget, SHA-256 failure fingerprinting (`fingerprint.py`), negative controls, and tested rollback |
| **Verification & Proof** | Rubber-stamps checklists and claims "tests should pass" | **Deterministic CLI scripts** + **`audit-agent-run-evidence`** + **8-vector `diff-reviewer`** inspecting untracked files and raw `git diff` after compaction |
| **Cross-Session Memory** | Forgets bug root-causes, API quirks, and architecture next session | Zero-API local **TF-IDF Memory Bank** (`memory-bank.cjs`) synced with `gotchas.md` + `project-instructions-improver` drift reconciliation |
| **Long-Horizon Task State** | Drops pending subtasks when context windows compact | File-backed **Beads Task DAG** (`beads-tracker.cjs`) with dependency unblocking and mandatory verification evidence before closing tasks |
| **Security & Guardrails** | Relies on polite prompt instructions alone | **Three-Tier Defense**: `PreToolUse` AST/command guard (`pre-tool-guard.cjs`) + Antigravity Sandbox + Docker/DevContainer cgroup isolation |
| **Real-World Tooling** | Fragile `curl` scrapes, generic UI slop, and GUI blind spots | **Scrapling** (`--ai-targeted` prompt-injection filtering), **`cli-anything`** (turn any GUI app into an agent-native CLI), **Anti-Slop + UI/UX Pro Max**, and **Comp-Bio** provenance |

---

## 🔄 End-to-End Execution Lifecycle

```mermaid
flowchart LR
    Goal([User Goal]) --> Route{Diff-Sized Route}
    Route -->|Spike| Probe[1 Read-Only Probe -> Answer]
    Route -->|Bounded <= 3 files| TDD[Strict TDD Loop]
    Route -->|Architectural > 3 files| Plan[Architect Planner / EGM Draft]
    Plan --> RedTeam[Fresh-Context Goldfish /<br/>Critical Plan Review]
    RedTeam --> Gate{User Sign-Off}
    Gate -- Approved --> TDD
    TDD --> Review[8-Vector Diff Reviewer<br/>+ Untracked Files]
    Review --> Verify[Runtime Verification<br/>Concrete CLI Evidence]
    Verify --> MemSync[Memory Bank Sync &<br/>Beads DAG Close]
    MemSync --> Done([Verified Deliverable])
```

---

## ⚡ 60-Second Quickstart

```bash
# 1. Clone repository
git clone https://github.com/SamDozer/antigravity-elite-harness.git
cd antigravity-elite-harness

# 2. Install your domain profile (copies hooks, engines, agents, global-core.md, and selected skills)
# Linux / macOS:
./install.sh --profile=frontend    # Core (28) + Frontend/UI/Electron (17)
./install.sh --profile=bio         # Core (28) + Comp-Bio (10)
./install.sh --profile=full        # Everything (all 55 skills)

# Windows PowerShell:
.\install.ps1 -Profile frontend    # Core + Frontend/UI/Electron (recommended for general dev)
.\install.ps1 -Profile bio         # Core + Computational Biology
.\install.ps1 -Profile full        # Everything (all 55 skills)

# 3. Run full repository validation & runtime verification suite
npm run verify
```

**Installer & Runtime Options:**
- **Lean Default Rules:** Installers deploy **only `rules/global-core.md` (`3.12 KB`)** by default. Pass `--all-rules` (`-AllRules`) to install all 16 rules.
- **Preview / Rollback:** Pass `--dry-run` (`-DryRun`) to preview, or `--uninstall` (`-Uninstall`) to cleanly remove harness files and restore your latest backup.
- **Optional Web Scraping Runtime:** `pip install "scrapling[ai]"` enables `scrapling extract --ai-targeted` and `scrapling mcp` (`scrapling install --force` installs headless browsers).
- **Optional Worktree-Aware Git Gate:** Copy [templates/git/pre-commit](templates/git/pre-commit) to `.git/hooks/pre-commit` and set `.git/workflow-test-cmd`.

---

## ⚙️ Core Automation Engines & Hooks

| Component | Path | Purpose |
| :--- | :--- | :--- |
| **Persistent Memory Bank** | [`memory/memory-bank.cjs`](memory/memory-bank.cjs) | Local zero-API TF-IDF cross-session memory (`record`, `recall`, `stats`, `sync-gotchas`) using portable `os.homedir()` |
| **Beads Task DAG** | [`tasks/beads-tracker.cjs`](tasks/beads-tracker.cjs) | Context-resilient dependency graph (`init`, `add`, `next`, `update`, `graph`, `status`) requiring evidence to close tasks |
| **Pre-Tool Safety Guard** | [`hooks/pre-tool-guard.cjs`](hooks/pre-tool-guard.cjs) | `PreToolUse` hook blocking SSH/SAM credential reads and forcing interactive approval on destructive commands |
| **Post-Tool Audit Logger** | [`hooks/post-tool-audit.cjs`](hooks/post-tool-audit.cjs) | `PostToolUse` telemetry and file-mutation audit trail |
| **Trace Analyzer** | [`observability/trace-analyzer.cjs`](observability/trace-analyzer.cjs) | Parses `transcript.jsonl` runs for step counts, errors, and latency bottlenecks |
| **Local Port Guard** | [`observability/port-guard.ps1`](observability/port-guard.ps1) | Prevents port collisions across concurrent local dev servers |
| **CI & Portability Gate** | [`scripts/validate.js`](scripts/validate.js) | Audits `plugin.json`, rule token budgets, zero unpinned runtime installs, 4-layer skills, BOM-free JSONs, and zero hardcoded personal paths |
| **4-Layer Skill Validator** | [`scripts/validate_skills.py`](scripts/validate_skills.py) | Enforces `SKILL.md` ≤ 350 lines & ≤ 15 KB, explicit `Use when` / `Do NOT use when` triggers, and 4-layer structure across all 55 skills |
| **Knowledge Graph Builder** | [`scripts/update-graph.cjs`](scripts/update-graph.cjs) | Regenerates [`graphify-out/GRAPH_REPORT.md`](graphify-out/GRAPH_REPORT.md) and interactive visualizer |

---

## 📜 16 Operational Rules (`rules/`)

By default, only **`global-core.md`** (`3.12 KB`, < 1,000 tokens) is installed to keep per-turn context overhead minimal. Pass `--all-rules` / `-AllRules` to opt into specialized rules.

| Rule File | Size | Install Mode | What It Enforces |
| :--- | :---: | :---: | :--- |
| [`global-core.md`](rules/global-core.md) | `3.12 KB` | **Default** | Bias to action, runtime verification, 4-layer skills, RBAB, memory/Beads, Scrapling scraping, and `Spike`/`Bounded`/`Architectural` routing |
| [`GEMINI.md`](rules/GEMINI.md) | `5.26 KB` | Opt-in | Extended global engineering guidelines (4-angle simplification, deterministic math, 3-tier security, single-axis dataviz) |
| [`ponytail.md`](rules/ponytail.md) | `3.99 KB` | Opt-in | Lazy Senior Dev mode — YAGNI, deletion beats addition, shortest complete diff |
| [`superpowers-methodology.md`](rules/superpowers-methodology.md) | `3.63 KB` | Opt-in | Strict TDD (`Red -> Green -> Refactor`), skill-first protocol, and root-cause debugging |
| [`universal-quality-gate.md`](rules/universal-quality-gate.md) | `8.97 KB` | Opt-in | Independent QA authority, severity classification, and evidence-backed verdicts |
| [`goal-sloc-debloat.md`](rules/goal-sloc-debloat.md) | `3.19 KB` | Opt-in | Aggressive SLOC debloating and anti-over-engineering guardrails |
| [`python-library-first.md`](rules/python-library-first.md) | `5.27 KB` | Opt-in | Evaluates mature Python/stdlib libraries before writing custom code from scratch |
| [`electron-first.md`](rules/electron-first.md) | `2.99 KB` | Opt-in | Electron-first desktop architecture (`contextIsolation: true`, preload IPC, `.exe` packaging) |
| [`adaptive-responsive-ui.md`](rules/adaptive-responsive-ui.md) | `9.05 KB` | Opt-in | Responsive layouts across 320px–1920px viewports, Electron window resizing, and 200% zoom |
| [`modern-frontend-design.md`](rules/modern-frontend-design.md) | `14.00 KB` | Opt-in | Dark-first tokens, purposeful motion, typography discipline, and WCAG AA accessibility |
| [`browser-chrome-devtools-playwright.md`](rules/browser-chrome-devtools-playwright.md) | `1.38 KB` | Opt-in | Browser automation routing across Chrome DevTools and Playwright MCP tools |
| [`local-port-allocation-guard.md`](rules/local-port-allocation-guard.md) | `3.25 KB` | Opt-in | Tracks and avoids local port collisions across projects |
| [`last30days-search.md`](rules/last30days-search.md) | `0.96 KB` | Opt-in | Multi-source recent trend and community research routing |
| [`reddit-digest-routing.md`](rules/reddit-digest-routing.md) | `0.46 KB` | Opt-in | Routes wide Reddit surveys to `reddit-digest` via Parallel (never `reddit.com`) |
| [`web-research-routing.md`](rules/web-research-routing.md) | `1.14 KB` | Opt-in | Tiered web research routing: Parallel search/fetch, cached Reddit reads, Scrapling, no bot-check bypass |
| [`avoid-ai-writing-routing.md`](rules/avoid-ai-writing-routing.md) | `0.83 KB` | Opt-in | Routes messages, emails and drafts to `avoid-ai-writing` before sending |

---

## 🗂️ 55 Modular 4-Layer Skills Inventory

Every skill follows **4-layer progressive disclosure**: lean `SKILL.md` (≤ 350 lines, ≤ 15 KB, explicit `Use when` & `Do NOT use when` triggers), deterministic `scripts/`, on-demand `references/`, and copyable `assets/`.

### Core Engineering, Agent Reliability, Discovery & Productivity (28 Skills — All Profiles)

| Skill | Purpose | Bundled Scripts / Key Tools |
| :--- | :--- | :--- |
| **`architect-planner`** | Read-only architecture planning, Beads DAG decomposition, fresh-context Critical Plan Review, HTML plan template | `validate_plan.py`, `plan-template.html` |
| **`elephant-goldfish-model`** | Google's EGM: full-context drafting (Elephant) + 10 fresh-context subagent reviewers & doc-to-code drift checks (Goldfish) | `check_egm_spec.py`, 10 reviewer prompts |
| **`diff-reviewer`** | 8-vector adversarial diff reviewer (security, leaks, minimalism, scientific integrity, untracked files, post-compaction re-audit) | `review_diff.py` |
| **`break-ai-fix-loops`** | Halts ineffective AI patch loops with SHA-256 failure fingerprints, 3-attempt budget, negative controls, and rollback | `fingerprint.py`, `test_fingerprint.py` |
| **`audit-agent-run-evidence`** | Audits agent/MCP completion claims against verifiable traces, checkpoints, and exit codes | `audit_evidence.py` |
| **`agent-harness-fault-injection`** | Deterministic fault-recovery testing for sandboxes, MCP timeouts, worker restarts, and checkpoints | `validate_fault_schedule.py` |
| **`review-multi-agent-orchestration`** | Audits swarm, supervisor, and parallel agent DAGs for write collisions, deadlocks, and lease handoffs | `check_orchestration_dag.py` |
| **`project-instructions-improver`** | Creates, audits, and tightens repo `CLAUDE.md` / `GEMINI.md` / `AGENTS.md` and reconciles against `gotchas.md` / `memory-bank.cjs` | `audit_instructions_md.py` |
| **`cli-anything`** | 7-phase methodology turning any GUI/desktop app into an agent-native Python CLI (`--json`, REPL, tests) + CLI-Hub | `validate_harness.py`, `repl_skin.py`, `skill_generator.py` |
| **`scrapling`** | Default web scraping framework (`scrapling extract --ai-targeted`, JS rendering, adaptive parsing, spiders, MCP) | `check_scrapling.py`, Python examples |
| **`find-skills`** | Discovers and vets open agent skills via `npx skills`, `skills.sh`, and `agenticskills.io` | `check_skill_source.py` |
| **`archify`** | Generates interactive architecture diagrams (10 types), architecture diagnoses, and PR walkthroughs | `check-render-output.mjs` |
| **`codebase-design`** | Deep-module interface design, seam placement, and AI-navigable TypeScript/Electron architecture | Deep-module references |
| **`karpathy-guidelines`** | Surgical changes, assumption surfacing, anti-overcomplication, and verifiable success criteria | Behavioral checklist |
| **`setup-pre-commit`** | Wires Husky + lint-staged (Prettier) + typecheck + tests in JS/TS repos | Hook templates |
| **`setup-ts-deep-modules`** | Enforces deep-module boundaries in TypeScript repos with `dependency-cruiser` | Cruiser config templates |
| **`context7-mcp`** | Live library/framework documentation and up-to-date API references via Context7 MCP | MCP workflow guide |
| **`ctx-doctor`** | Diagnoses `context-mode` MCP installation and health as a structured table | Context-mode diagnostics |
| **`ctx-stats`** | Reports context-window savings and compression metrics from `context-mode` | Context-mode telemetry |
| **`ctx-upgrade`** | Upgrades `context-mode` to the latest verified release | Upgrade workflow |
| **`caveman`** | Ultra-terse, minimal-token, filler-free technical response mode (`/caveman`) | Terse output rules |
| **`i-have-adhd`** | Action-first, numbered, zero-fluff response shaping for ADHD readers (`/i-have-adhd`) | `check_adhd_output.py` |
| **`documentation-writer`** | Diátaxis technical writer (Tutorials, How-to Guides, Reference, Explanation) | `check_diataxis_doc.py` |
| **`last30days`** | Multi-source research across Reddit, X, YouTube, HN, GitHub, arXiv, and news over the last 30 days | `briefing.py`, `box_chrome_login.py` |
| **`reddit-digest`** | Wide Reddit survey across topics and subreddits (last 30 days) via Parallel's search index only, never `reddit.com` | `reddit_digest.py` |
| **`avoid-ai-writing`** | Audits and rewrites English prose to remove AI writing patterns, for messages, emails and drafts (from `conorbronsdon/avoid-ai-writing`, MIT) | `detect.js`, `diff-spans.js`, `normalize-quotes.js` |
| **`anki`** | Atomic spaced-repetition flashcard creation and duplicate checking via AnkiConnect | `create_card.py`, `list_cards.py` |
| **`exam-study-guide-predictor`** | Marks-driven exam study guides, emphasis extraction, scan enhancement, and evidence-weighted predictions | `extract_emphasis.py`, `enhance_scan.py`, `anki_import.py` |

### Frontend, UI Systems, Charts & Electron Desktop (17 Skills — `--profile=frontend` / `full`)

| Skill | Purpose | Bundled Scripts / Key Tools |
| :--- | :--- | :--- |
| **`antislop`** | Purpose-tested UI, WCAG accessibility, mobile layout, copywriting, code hygiene, and pixel-level QA filter (`during`/`after`) | `contrast-check.py`, 10 `pixel/*.py` scripts |
| **`ui-ux-pro-max`** | Searchable UI/UX intelligence: 80 styles, 194 product palettes, 74 font pairings, 141 UX guidelines, 23 stacks | `search.py`, `design_system.py` |
| **`app-ui-system`** | Dense dark-first application UI system for dashboards, Electron apps, and SaaS consoles | `check_contrast.py`, `tokens.css` |
| **`web-editorial-design`** | Expressive typography, editorial layouts, and orchestrated motion for marketing/landing pages | `audit_typography.py` |
| **`frontend-design`** | Distinctive, intentional web UI craft avoiding generic AI defaults | Design direction references |
| **`taste-skill`** | Art direction, layout taste, reference-image grounding, and 134 brand `DESIGN.md` references | `consistency.mjs`, `copy-lint.mjs` |
| **`tailwind-design-system`** | Tailwind CSS token architecture, CVA component variants, dark surfaces, and fluid patterns | `audit_tailwind_tokens.py`, `tokens.tailwind.css` |
| **`frontend-interaction-states`** | Loading skeletons, empty states, optimistic rollbacks, error boundaries, keyboard focus, 375px–1440px | `check_state_coverage.py` |
| **`electron-development`** | Secure Electron desktop architecture (`contextIsolation`, preload IPC bridges, multi-window, `electron-builder`) | `audit_electron_security.py`, `preload.template.ts` |
| **`ghost-qa`** | Headless Playwright multi-viewport QA (`375px`/`768px`/`1440px`) catching hydration, overflow, and a11y traps | `check_responsive_css.py` |
| **`ui-visual-qa`** | Closed-loop Playwright visual QA across light/dark modes, console/hydration checks, and contrast audits | `visual_audit.mjs` |
| **`data-viz-ui`** | Interactive SVG/Canvas visualizations, virtualized tables (>1k rows), and colorblind-safe palettes | `export_viz_helper.js` |
| **`flint-chart-author`** | Authoring and validating single/faceted `flint-chart` specifications via MCP | Flint chart schema refs |
| **`flint-board-author`** | Multi-chart Flint dashboards, KPI tiles, and overview+detail layouts | Flint board layout refs |
| **`flint-interaction-author`** | Interactive Flint chart behaviors: annotations, zoom, brush, filter, legend toggle | Flint interaction refs |
| **`flint-theme-author`** | Custom Flint `ThemeSpec` JSON design tokens from brand guidelines or palettes | Flint theme token refs |
| **`flint-app-author`** | Mounting, linking, and reading `onChange` state from `flint-chart` in JS/TS/React apps | Flint app integration refs |

### Computational Biology & Scientific Reasoning (10 Skills — `--profile=bio` / `full`)

| Skill | Purpose | Bundled Scripts / Key Tools |
| :--- | :--- | :--- |
| **`bio-orchestrator`** | Meta-router and reproducibility gate for bioinformatics workflows and binary file headers (`.npy`, `.xtc`, `.h5ad`) | `inspect_biofile.py` |
| **`biopython`** | Sequence I/O (`Bio.SeqIO`), alignments, NCBI Entrez, BLAST, PDB, phylogenetics, and N50/GC% QC | `seq_stats.py`, 8 domain refs |
| **`scanpy`** | Single-cell RNA-seq (`scRNA-seq`) analysis on `AnnData` (`.h5ad`) matrices: QC, UMAP, Leiden, markers | `qc_analysis.py`, `analysis_template.py` |
| **`structural-bio-md`** | Protein structures (PDB/mmCIF), AlphaFold pLDDT confidence filtering, docking, and MD simulations | `validate_pdb.py` |
| **`bio-sequence-stats`** | Genomic coordinate hygiene, differential expression, and Benjamini-Hochberg FDR / Bonferroni guards | `stats_guard.py` |
| **`bio-literature-grounding`** | Live REST verification of UniProt, PDB, Ensembl, and PubMed identifiers to prevent hallucinated accessions | `verify_ids.py` |
| **`hpc-containers-pipelines`** | SLURM batch script validation, Apptainer/Singularity containers, and Nextflow/Snakemake orchestration | `validate_slurm.py`, `slurm_template.sh` |
| **`scientific-figures`** | Peer-reviewed journal figure formatting (300+ DPI, single-axis, accessible palettes) | `check_figure.py`, `pub_style.mplstyle` |
| **`nature-figure`** | Submission-ready multi-panel scientific figures in Python/R, chart atlas, and SVG mechanism schematics | `audit_figure_collisions.py`, `audit_svg_schematic.py` |
| **`falsify`** | Scientific falsification thinking protocol with adversarial disproof, Bayesian posteriors, and Brier scoring | `score_ledger.py`, `thinking-ledger.md` |

---

## 🛡️ 8 RBAB Agent Roles (`agents/`) & Production Templates (`templates/`)

- **8 Least-Privilege Agent Roles ([`agents/ROLES_AND_BOUNDARIES.md`](agents/ROLES_AND_BOUNDARIES.md)):** `architect` (read-only), `developer` (TDD), `qa-engineer` (fuzzing/mutation), `security-auditor` (read-only SAST), `debugger`, `performance-engineer`, `researcher` (read-only), and `scientific-reviewer`.
- **Drop-In Templates ([`templates/`](templates/)):**
  - **Sandbox & Containers:** `templates/sandbox/` (`Dockerfile.sandbox`, `docker-compose.sandbox.yml`, `devcontainer.json`)
  - **Git & CI/CD Security:** `templates/git/pre-commit` (worktree-aware), `templates/git-security/` (`gitleaks.toml`, `.pre-commit-config.yaml`), `templates/ci-cd/` (`semgrep.yml`, `agent-pipeline.yml`)
  - **3-Stage Review Prompts:** `templates/review-workflow/` (`1-planning.md`, `2-critical-plan-review.md`, `3-production-readiness-review.md`)
  - **Mutation & Property Testing:** `templates/testing/` (`stryker.config.json.template`, `mutmut.ini.template`, `fast-check.example.ts`, `hypothesis_example.py`)
  - **Scientific Provenance:** `templates/science-provenance/` (`Snakefile.template`, `dvc.yaml.template`, `params.yaml.template`, `provenance_tracker.py`)

---

## 🧪 Live Verification & CI Scorecard

| Suite / Gate | Scope | Result | Status |
| :--- | :--- | :---: | :---: |
| **`scripts/validate.js`** | `plugin.json` schema, 16 rule budgets, supply chain, 55 skills, 270 BOM-free JSONs, 0 hardcoded paths | **22/22 Passed** | ✅ Pass |
| **`scripts/validate_skills.py`** | 4-layer structure, `SKILL.md` ≤ 350 lines & ≤ 15 KB, explicit `Use when` / `Do NOT use when` | **55/55 Skills Passed** | ✅ Pass |
| **`tests/run-audit.cjs`** | Memory Bank, Beads DAG, Pre-Tool Guard, Trace Analyzer, 4-Layer Gate, Bio Tools, Core/Frontend CLIs | **7/7 Suites Passed** | ✅ Pass |
| **GitHub Actions (`ci.yml`)** | Zero-dependency Node 20 + Python 3.11 verification gate on every push & PR | **Passing** | ✅ Pass |

---

## 📚 Deep Technical Documentation

* [Setup Capabilities, Boundaries & Verified Self-Test Report](docs/capabilities-and-selftest.md)
* [System Architecture & 5 Failure Modes](docs/architecture.md)
* [Three-Tier Security Architecture](docs/security-architecture.md)
* [Memory Bank & Beads Task DAG](docs/memory-and-beads.md)
* [Role-Based Boundaries & CI/CD Pipeline](docs/rbab-and-ci.md)
* [Computational Biology & Provenance](docs/comp-bio-provenance.md)
* [Knowledge Graph Architectural Report](graphify-out/GRAPH_REPORT.md)

---

## 🤝 Upstream Credits & Prior Art

* [Google Antigravity](https://antigravity.google/) · [Google Elephant-Goldfish Model](https://github.com/google/elephant-goldfish-model) · [Anthropic Skills](https://github.com/anthropics/skills)
* [Superpowers (`obra/superpowers`)](https://github.com/obra/superpowers) · [Ponytail (`DietrichGebert/ponytail`)](https://github.com/DietrichGebert/ponytail) · [ByteDance Deer-Flow](https://github.com/bytedance/deer-flow)
* [Agentic Awesome Skills (`sickn33/agentic-awesome-skills`)](https://github.com/sickn33/agentic-awesome-skills) · [CLI-Anything (`HKUDS/CLI-Anything`)](https://github.com/HKUDS/CLI-Anything) · [Vercel Skills (`vercel-labs/skills`)](https://github.com/vercel-labs/skills)
* [Scrapling (`D4Vinci/Scrapling`)](https://github.com/D4Vinci/Scrapling) · [Anti-Slop (`miqdadbadjuber/anti-slop`)](https://github.com/miqdadbadjuber/anti-slop) · [My AI Coding Workflow (`vaibhav-space/my-ai-coding-workflow`)](https://github.com/vaibhav-space/my-ai-coding-workflow)
* [Piebald-AI (`claude-code-system-prompts`)](https://github.com/Piebald-AI/claude-code-system-prompts) · [i-have-adhd (`ayghri/i-have-adhd`)](https://github.com/ayghri/i-have-adhd) · [Caveman (`JuliusBrussee/caveman`)](https://github.com/JuliusBrussee/caveman)
* [Microsoft Flint Chart](https://github.com/microsoft/flint-chart) · [Matt Pocock Skills](https://github.com/mattpocock/skills) · [Context Mode](https://github.com/mksglu/context-mode) · [Context7](https://github.com/upstash/context7) · [Archify](https://github.com/tt-a1i/archify) · [Taste Skill](https://github.com/Leonxlnx/taste-skill) · [Karpathy Guidelines](https://github.com/multica-ai/andrej-karpathy-skills)

---

## 📄 License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Antigravity Contributors.
