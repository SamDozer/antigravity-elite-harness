---
name: archify
description: "Use when turning codebases, plans, or ideas into interactive architecture diagrams (10 diagram types), architecture diagnoses, or PR walkthroughs. Do NOT use when editing single functions or running unit tests."
source_repo: tt-a1i/archify
license: MIT
---
# Archify

Run commands from your working directory. Unless the user names another location, give each new artifact request its own folder `.archify/<type>-<slug>-<YYYYMMDD-HHMMSS>/` there (local time, chosen once): keep the candidate and `<slug>.html` in it and reuse it for repairs. Native diagrams use `candidate.json` with `meta.output` relative to the working directory; explainers may use `candidate.archify.md` and a portable output filename. A later request gets a new folder. Replace `bin/archify.mjs` in every command with the installed package's absolute path, or its path relative to your working directory; CLI input and output paths resolve from that directory.

For a native diagram of a real codebase, read [Repository authoring](references/repository-authoring.md) while tracing the requested behavior. A system description uses the native steps below; a frozen candidate uses the handoff path.

## Choose the artifact

- For drawing a system, flow, schema or history, use a native diagram and the Type router. Deliver the requested diagram through `finalize`; code analysis is a separate mode.
- For local repository architecture health, module coupling, cycles, layer violations, large files, complexity hotspots or refactoring orientation, use Code Analysis below; the agent handles commands and no architecture JSON is required.
- For a guided walkthrough, animated/static dual-theme SVG, interactive stage player, or 1080p MP4/WebM video over one or more native diagrams, read [Story authoring](references/story-authoring.md). Use `story draft`/`attach` to add playback to a native Viewer, or `story validate`/`svg`/`stage`/`video` for declarative component choreography.
- Only when the user explicitly asks to explain or visualize a pull request, a branch change or a `git diff`, or to attach change diagrams to a PR, or names the companion skill `archify-pr` when installed, read [PR review authoring](references/pr-review.md) first: it covers the three-dot diff, change-marked merged-superset views and the `pr validate` / `pr build` / `pr attach` loop.
- Use `explainer` directly when the user asks for a page or explainer (“做成一页”, “用页面讲”, “answer with a page”). Skip the offer. For any Explainer you make, read [Explainer authoring](references/explainer-authoring.md), write the complete draft, and run `finalize explainer` for validation, atomic delivery and artifact checks. Use panel patch for local revisions.
- Explainer mode is `offer` by default. A rules line `[archify explainer: <mode>]` in context selects another mode. An instruction in the conversation overrides it for that conversation.
  - `offer` (default, no line needed). Never generate a page unasked. If a complex flow or process, diagnosis or troubleshooting result, option comparison, trade-off or decision, test or review report, or structured plan needs tables, steps or several sections to read well, answer in text first. End with at most one brief offer per conversation for an offline, shareable one-page Explainer that leads with the conclusion and uses interactive diagrams and structured panels. Say that asking for an explainer makes it directly and give the rules to enable automatic pages or silence offers. Once you have offered, skip the offer on later turns in that conversation.
  - `on-demand`. Make a page only when asked and never offer one.
  - `proactive` (opt-in). Also make a page unasked for the complex structured answers eligible for `offer`.
  - `always-on` (opt-in only). Every eligible reply that reaches a conclusion also gets a compact page of at most four panels.
- In every mode, neither generate nor offer a page for small talk, short or one-line answers, ordinary code edits or fixes, routine status updates (“done, tests pass”), raw command output, a requested native diagram, or text-only or no-page requests (“只要文字”, “不用做页面”). The same exclusions apply when the user names another page tool or another skill already made a page for that reply. Make at most one page per reply.
- Only when the user asks to switch modes, write or replace one `[archify explainer: <mode>]` line in the current agent's global rules file (such as `~/.codex/AGENTS.md`, `~/.claude/CLAUDE.md` or `~/.config/devin/AGENTS.md`) and name the file. Use `[archify explainer: on-demand]` for “关闭 explainer 提示” or “only make pages when I ask”, `[archify explainer: proactive]` for “以后复杂问答默认自动生成” or “auto-make explainer pages for complex answers”, and `[archify explainer: always-on]` for “always make a page”. Deleting the line restores `offer`. Never switch to `proactive` or `always-on` unasked.

## Existing candidate handoff

When the user supplies a frozen candidate, run `finalize` first as one CLI invocation. Its passing receipt completes the automated gates; follow any visual review recommendation under Delivery before claiming visual quality. For repair, follow step 5.

`finalize` includes a bounded update check in its delivery receipt; see Update awareness.

## Native diagram authoring

Use this path for ordinary generation. Read branch references only when their stated trigger applies.

1. Choose `architecture`, `workflow`, `sequence`, `dataflow`, `lifecycle`, `erd`, `class`, `tree`, `timeline`, or `waterfall` from the question.
2. Use the exact schema and example paths in the Type router without listing their directories. Read [Authoring defaults](references/authoring-defaults.md) and the mode's example in a bounded batch separate from project documents and complete schemas so neither is truncated; recover any missing section before writing. For a new Architecture, use `"layout": {"mode": "auto"}` and leave component positions to the renderer. Take component and relationship fields from the matching showcase example. Preserve any layout the user supplied. For every mode except Architecture, also read the mode and common schemas. Read the relevant schema definition before choosing any new field, enum, or constrained text, especially boundary kinds. Examples teach shape, not facts. Use fresh IDs, wording, and layout. Go directly to the candidate without preliminary help, doctor, starter validation, temporary diagrams, or output-path listing. Query brands only for an explicitly requested mark; read [Brand marks](references/brand-marks.md) for an unknown mark with a user-provided URL.
3. Once the requested scope and, for a real codebase, [source evidence](references/repository-authoring.md) are covered, write the complete candidate directly without planning coordinates in prose. Choose Architecture abstraction and connected placement using Authoring defaults before coordinates: show the main user journey and necessary branches, preserve control roles and behavior-changing conditions, and leave enough room for actual relationship labels. No node, relationship, source, view, card, or boundary count is a target or ceiling. Use automatic routes first; add explicit routing only for necessary branch, return, supplied geometry, or measured repair. Set `meta.quality_profile` to `"showcase"` unless the user requests dense `standard`. For a grid ERD with automatic canvas, placement and routing, omit `layout.entityW` and entity `width` to fit fields. With a fixed view box, pinned table or manual route, size wide tables explicitly. For ERD, use a table-first layout: show every physical column in `entities[].attributes`, keep its SQL type and source comment, state every key role a column carries (`key` takes a role or a list, so a junction column is `["pk", "fk"]`, and every `fk` column also needs `references` like `"orders.id"`), and never move columns into cards as a substitute for the table. Classify tables into functional domains before placement, give each domain a concise `tag`, and place its members in one solid rectangle of grid cells — a single row, a single column, or a filled rectangular block, not an L or diagonal. A tagged table always needs `row`/`col`, because absolute coordinates have no grid cells and a domain whose tables do not fill one rectangle cannot be drawn as a band: the renderer reports `erd/domain-not-drawn` instead of publishing a diagram that cannot name the domain. A multi-domain schema reads best as one domain per column — each `tag` a vertical run — because the reader scales a wide canvas up to the reader width and shrinks a tall one until the page fits, so the wide arrangement is the one that stays complete and legible inside a laptop viewport. A schema-first ERD over roughly 8 tables or 50 fields is itself a dense map: author its first complete-field pass at `standard` and upgrade only once the layout still reads.
4. Once the complete first candidate is written, run `finalize` directly. Its first gate is showcase validation; successful first drafts need no separate pre-validation. Keep the candidate unchanged while the command runs:

   ```bash
   node bin/archify.mjs finalize <type> <candidate.json> <output.html> --quality showcase --json
   ```

   For a repository-backed candidate, include evidence on the first draft and use the complete first command: `node bin/archify.mjs finalize <type> <candidate.json> <output.html> --repo-root <repo-root> --quality showcase --json`. Pass the `--quality` that matches `meta.quality_profile`, such as `standard` for a dense first ERD pass.

   A passing receipt proves the included `validate`, `deliver`, strict `check`, and real-browser `browser-check` gates passed. Use its compact summary; run standalone commands only for a separate request or focused failure diagnosis. After a passing Architecture finalize with `codeAnalysisOffer`, end the delivery summary with the [Architecture Diagnosis section](references/delivery-contract.md#architecture-diagnosis-offer) in the user's language, once per repository in the task. Skip it if the user already asked for or declined analysis. Wait for yes before running the offered command.

5. A non-zero exit is never success. Read compact stdout or `evidence.summaryReceipt`, then [repair the failed gate](references/delivery-contract.md#failed-finalize-and-candidate-repair), including its repair limit. Preserve requested meaning and source evidence. For several tangled Architecture routes, read [Architecture layout repair](references/architecture-layout-repair.md); for measured field or geometry failures, read [Authoring contract](references/authoring-contract.md). Edit the connected neighborhood and rerun the complete `finalize` command from step 4. Once a run has reached `browser-check`, the output path owns that evidence: give every later run its own `--out-dir <folder>/review-<n>`.

## Update awareness

`finalize` and standalone `deliver` include `update` in their receipts. Do not run a separate check for the same delivery. If `update.noticeRequired` is true, read `references/update-awareness.md` and keep one compact update notice in your final response to the user, even after a quality gate fails. For a task with several diagrams, mention the update once in the final response. Snooze or ignore a reminder only when the user explicitly asks; never install or update on your own initiative.

Before the first candidate, use the authoring references and relevant repository source, not Archify implementation or tests. Inspect Archify implementation if diagnostics remain unactionable after focused repairs.

## Detailed Reference

For complete rules, options, and schemas, read `references/guide.md`.
