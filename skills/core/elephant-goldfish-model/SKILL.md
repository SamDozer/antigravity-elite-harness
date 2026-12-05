---
name: elephant-goldfish-model
description: "Google's Elephant-Goldfish Model (EGM) for designing software specifications with full context (Elephant) and reviewing drafts or designs with fresh-context subagents (Goldfish) to expose blind spots and doc-to-code drift. Use when brainstorming feature specs, drafting design_draft.md, running multi-perspective fresh-context design reviews, resolving review findings, or checking design docs for drift against live code. Do NOT use when making trivial 1-3 file bounded bugfixes or running final git diff reviews (use diff-reviewer)."
source_repo: google/elephant-goldfish-model
license: Apache-2.0
risk: safe
---

# Elephant-Goldfish Model (EGM)

**Design with an elephant. Review with a goldfish.**
- **Elephant** holds your project context, codebase knowledge, and requirements to draft specifications.
- **Goldfish** reviewers examine the specification and referenced source files in **fresh subagent contexts** without earlier conversation history, exposing unstated assumptions and blind spots.

## Workflow Modes (`references/workflows/`)

Load the matching workflow spec on demand:

1. **Brainstorm (`references/workflows/egm-brainstorm.md`):** Explore requirements and trade-offs, challenge proposals with fresh reviewers, and save `assets/concepts_brief.template.md` as `concepts_brief.md`.
2. **Draft (`references/workflows/egm-draft.md`):** Turn the brief into `design_draft.md` section-by-section, pausing for user sign-off.
3. **Review (`references/workflows/egm-review.md`):** Dispatch fresh-context Goldfish subagents (`references/agents/`) against the draft and live code.
4. **Review Loop (`references/workflows/egm-review-loop.md`):** General-purpose multi-reviewer loop for non-software documents using custom standards.
5. **Resolve (`references/workflows/egm-resolve.md`):** Triage and resolve Goldfish review findings cleanly.
6. **Drift Report (`references/workflows/egm-drift-report.md`):** Compare `docs/designs/` against current source code and report divergences.
7. **Lite (`references/workflows/egm-lite.md`):** Fast single-pass design + review for medium-scope features.
8. **Bootstrap (`references/workflows/egm-bootstrap.md`):** Bootstrap directory `README.md` maps across a repository subtree.

## Goldfish Reviewer Personas (`references/agents/`)

- `design_critic.md`, `structural.md`, `codebase_details.md`, `implementation_readiness.md`
- `comprehension.md`, `inventive_catalyst.md`, `zoom_out.md`, `style.md`, `synthesizer.md`

Document quality rubrics live in `references/standards/` (`heilmeier-standard.md`, `feature-spec-standard.md`, `implementation-readiness-standard.md`, `zoom-out-standard.md`).

## Deterministic Spec Check

Before dispatching Goldfish reviewers, validate that the brief or spec has required sections and valid local file references:

```bash
python scripts/check_egm_spec.py --spec concepts_brief.md
```
