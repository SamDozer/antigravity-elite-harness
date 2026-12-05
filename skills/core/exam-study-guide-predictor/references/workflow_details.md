# Extended Reference

**HTML (default): start from `assets/guide-template.html` and follow `references/study-guide-design.md`.** That is the house style: stain-named colours with one fixed meaning each, a tonight's plan built from the real clock, and per-lecture **slide cards** (the real slide rendered with `scripts/slide_images.py`, then its exam angle, decoded labels and numbered steps). It also has interactive past-paper and practice banks. Read `references/output-format.md` for the section catalog (what activates when) and the .docx route. Assemble only the justified sections, ordered by marks, grouped by doctor when several teach the course.

### Step 6 — Self-check and coverage audit

Before delivering, verify:
- no predicted question touches dropped or out-of-scope material;
- every purple item is verbatim, sourced, dated, and marked recorded/reported; superseded statements are shown as superseded;
- every prediction names its signals and source tags; confidence isn't inflated;
- predicted marks cover the paper per the coverage budget (§1b), split per doctor where relevant;
- **coverage count matches:** the number of source pages in (every PDF page + every photo) equals the number of pages in the ledger, each with a status (read / partly illegible / BLANK-checked). `enhance_scan.py` prints and saves this count (`scans/_inventory.json`); **stop and fix any mismatch or any BLANK page before delivering** — never let a page disappear silently;
- every slide file went through the emphasis pass; student annotations weren't counted as the professor's;
- **every answer used as a key has a provenance tag** (official key / graded correct / student's own / derived from slides), and only the first two were treated as correct answers;
- repeat counts are per **distinct exam sitting** (versions 2a/2b of one quiz and copies on revision sheets count once);
- every photographed page was enhanced, and pages needing it were read twice (see `reading-images.md` §3); every uncertain or illegible reading is listed for the student with its photo and tile name; no HIGH prediction rests on an unconfirmed reading; scientific errors found on a page are in the audit, not silently fixed;
- every outside-source addition is flagged;
- the solving-layer coverage audit (`solving-layer.md` §17) passes; where a topic has no real example, say so instead of inventing one;
- the "Checked and skipped" list names every section that didn't activate.

Then save the file and present it. Keep the closing message short: sections built, top HIGH predictions, and the one extra source that would most improve the prediction.

### Step 7 — Retention (only if the student said yes in intake)

Follow `references/spaced-repetition.md`: build atomic cards from the HIGH/MEDIUM predictions and purple facts, show a sample, and on approval push them into Anki with `scripts/anki_import.py` (or hand over the CSV); or write `learn-faster-handoff.md` for the Enhanced Learn FASTER kit. If the student didn't opt in, skip this step entirely.

## What good output looks like

- A student can revise from it under time pressure and walk in knowing what to expect and how to answer it.
- Predictions are honest about confidence — no bluffing a weak signal as guaranteed — and every claim can be traced to a slide, page, or past question.
- The professor's own words, methods, and terminology are preserved, not paraphrased into textbook language.
