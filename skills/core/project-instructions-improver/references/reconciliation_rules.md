# Memory vs. Project Instructions Reconciliation Rules

Adapted from `system-prompt-dream-claude-md-memory-reconciliation.md` (`Piebald-AI/claude-code-system-prompts`) for agent-agnostic use with `CLAUDE.md`, `GEMINI.md`, `AGENTS.md`, `gotchas.md`, and `memory-bank.cjs`.

| Case | Signal | Required Action |
| :--- | :--- | :--- |
| **1. Memory is stale** | Checked-in instruction file and memory describe different procedures for the same task | Treat checked-in `CLAUDE.md` / `GEMINI.md` / `AGENTS.md` as authoritative; delete or rewrite the stale memory. |
| **2. Instructions may be stale** | A clearly newer memory explicitly corrects an outdated instruction | Do NOT silently rewrite checked-in instructions during background runs; annotate the memory and surface the drift to the user. |
| **3. Not a conflict** | Memory adds narrow detail or rationale not covered in instructions | Keep both untouched. |
