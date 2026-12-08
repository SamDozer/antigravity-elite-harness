---
name: project-instructions-improver
description: "Creates, audits, and improves repository-level agent instruction files (CLAUDE.md, GEMINI.md, AGENTS.md) and reconciles them against persistent project memories (gotchas.md / memory-bank.cjs). Adapted from Piebald-AI/claude-code-system-prompts for all coding agents (Antigravity, Gemini CLI, Claude Code, Codex, Cursor). Use when initializing or tightening a repo's CLAUDE.md, GEMINI.md, or AGENTS.md, or reconciling stale memories against checked-in rules. Do NOT use when writing end-user product docs (use documentation-writer) or editing global IDE rules."
source_repo: Piebald-AI/claude-code-system-prompts
license: MIT
risk: safe
---

# Project Instructions Improver (`CLAUDE.md` / `GEMINI.md` / `AGENTS.md`)

Works across **any** AI coding agent — Antigravity (`GEMINI.md` / `AGENTS.md`), Claude Code (`CLAUDE.md`), Codex (`AGENTS.md`), and Cursor (`.cursor/rules`).

## What Belongs in Project Instructions

1. **Exact Development Commands:** Build, lint, typecheck, full test suite, and **how to run a single test**.
2. **Big-Picture Architecture:** Non-obvious module boundaries, data flows, and invariants that require reading multiple files to understand.
3. **Imported Existing Rules:** Fold in key constraints from `.cursor/rules`, `.github/copilot-instructions.md`, and `README.md` without duplicating them verbatim.

## What to Strip Out (Zero Generic Fluff)

- Never include obvious advice ("write unit tests for utilities", "provide helpful error messages", "never commit API keys").
- Never dump a full directory tree of files that any agent can discover with `ls` / `find`.
- Never invent sections ("Tips for Development", "Support") that are not grounded in the repository.

## Reconciling Against Persistent Memory (`references/reconciliation_rules.md`)

When reconciling `gotchas.md` or `memory-bank.cjs` against `CLAUDE.md` / `GEMINI.md` / `AGENTS.md`:
- **Memory is stale:** Checked-in instructions supersede older conflicting memory entries $\to$ delete or update the memory.
- **Instructions may be stale:** Newer memory explicitly corrects an outdated instruction $\to$ flag the contradiction for the user rather than silently rewriting instructions.
- **Not a conflict:** Memory adds specific detail that narrows a rule $\to$ keep both.

## Deterministic Linter & Starter Template

Before committing an instruction file, run the deterministic linter:

```bash
python scripts/audit_instructions_md.py --file CLAUDE.md
```

Use `assets/PROJECT_INSTRUCTIONS.template.md` when initializing a new repository instruction file.
