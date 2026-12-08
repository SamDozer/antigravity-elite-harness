# Project Instructions (`CLAUDE.md` / `GEMINI.md` / `AGENTS.md`)

Guidance for AI coding agents working in this repository.

## Development Commands

```bash
# Install dependencies
npm install

# Run full test suite
npm test

# Run a single test file
npx vitest run path/to/file.test.ts

# Lint & typecheck
npm run lint && npm run typecheck
```

## Architecture Overview
- **Entrypoints:** Describe only non-obvious multi-file flows and module boundaries.
- **Data & State:** Name the single source of truth for schema/state.
- **Invariants:** List repo-specific rules that break silently if violated.
