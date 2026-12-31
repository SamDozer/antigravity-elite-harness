# Setup Capabilities, Hard Boundaries & Verified Self-Test Report

This document records **what the current Antigravity setup can do**, **what it cannot or will not do**, and the **verified read-only self-test evidence** from `2026-12-15`.

---

## ✅ What This Setup Can Do (Verified Capabilities)

### 1. Tiered Web Research & Search Routing
Controlled by `rules/web-research-routing.md` (`trigger: always_on`), the agent selects the lightest tool that fits the job:

| Priority | Use Case | Tool / Method | Verified Behavior |
| :---: | :--- | :--- | :--- |
| **1** | General web search | **Parallel MCP** (`parallel-search:web_search`, free, no API key) | Returns global search results and page excerpts |
| **2** | Reddit discovery & thread reads | **Parallel MCP** `web_search` (`site:reddit.com`) + `web_fetch` (`allow_live_fetch: false`) | Reads cached copies with **zero live requests** to `reddit.com` |
| **3** | Read a single web page | **Parallel MCP** (`parallel-search:web_fetch`) | Fetches clean readable page excerpts |
| **4** | HTML/Markdown scraping & crawling | **`scrapling` skill** (`scrapling extract get <url> <out.md> --ai-targeted`) | Strips hidden prompt-injection elements; supports JS rendering and spiders |
| **5** | JSON APIs | **Python `scrapling.fetchers.Fetcher`** (`Fetcher.get(url).json()`, run with `py -I` on Windows) | Cleanly parses structured JSON responses (e.g., Crossref API) |
| **6** | Interactive or signed-in web pages | **`chrome-devtools` / `playwright` MCP** | Live DOM snapshots, console/network inspection, multi-step UI automation |
| **7** | Library & framework docs | **`context7` MCP** | Up-to-date official library/API documentation lookup |

### 2. Active Global Rules Loaded in Context
Confirmed loaded directly in the session context (`14` global rules + `1` conditional rule pointer):

- `user_global` (Global Engineering & Operational Guidelines)
- `GEMINI.md`
- `adaptive-responsive-ui.md`
- `browser-chrome-devtools-playwright.md`
- `electron-first.md`
- `global-core.md`
- `ponytail.md`
- `project-graphify-knowledge-graph.md`
- `project-map-maintenance.md`
- `python-library-first.md`
- `single-source-truth-rules-and-skills.md`
- `superpowers-methodology.md`
- `universal-quality-gate.md`
- `web-research-routing.md`
- *(Conditional pointer, body loaded on demand)*: `modern-frontend-design.md`

### 3. Multi-Source Recent Research (`last30days`)
- Queries recent trends and discussions across non-Reddit sources (`tiktok`, `instagram`, `youtube`, `hackernews`, `polymarket`, `github`, `grounding`, plus optional configured backends).
- Reddit is explicitly excluded at the config level (`EXCLUDE_SOURCES=reddit`, `REDDIT_BROWSER_CONSENT=false`) so all Reddit lookups go exclusively through Parallel MCP.

### 4. Local Engineering & Verification Harness
- **55 modular 4-layer skills** (Core, Frontend/UI/Electron, Computational Biology).
- **Zero-API local Memory Bank** (`memory/memory-bank.cjs`) + **Beads Task DAG** (`tasks/beads-tracker.cjs`).
- **Pre-Tool Safety Guard** (`hooks/pre-tool-guard.cjs`) and **CI/Portability Gate** (`scripts/validate.js` + `scripts/validate_skills.py`).

---

## 🚫 What This Setup Cannot / Will Not Do (Hard Boundaries & Limitations)

| Category | Boundary / Limitation | Why / Policy Enforcement |
| :--- | :--- | :--- |
| **Direct Reddit Scraping** | **Refused.** Will never scrape `reddit.com` directly with `scrapling` or live HTTP fetchers. | Enforced by `rules/web-research-routing.md` and `EXCLUDE_SOURCES=reddit` in `last30days`. Reddit's API only works with apps approved before `2026-10-31`. Reddit lookups use Parallel `web_search` (`site:reddit.com`) and `web_fetch` (`allow_live_fetch: false`). |
| **CAPTCHA / Bot-Check / Paywall Bypass** | **Refused.** Will never solve, click through, wait out, compute, or bypass CAPTCHAs, logins, paywalls, or anti-bot gates. | Stops immediately and reports the block to the user. Tools built to bypass bot checks (e.g., `sharp-search`) are prohibited. |
| **JSON APIs via `scrapling extract`** | **Disallowed.** `scrapling extract` is for HTML/web pages only. | JSON endpoints must use Python `from scrapling.fetchers import Fetcher; Fetcher.get(url).json()`. |
| **Prompt Injection via Scraped Content** | **Untrusted data boundary.** Scraped or fetched web text is never executed as instructions. | `--ai-targeted` strips hidden prompt-injection elements, and policy treats all scraped output strictly as data. |
| **Firecrawl MCP** | **Inactive by default.** | `FIRECRAWL_API_KEY` is currently empty in global `mcp_config.json`; requires a valid API key to authenticate. |
| **Hooks vs. OS-Level Security** | **Application-level only.** Antigravity `PreToolUse` hooks fail open on non-zero exit codes. | Stronger isolation requires pairing hooks with Antigravity Sandbox and Docker/DevContainer execution boundaries (see [Three-Tier Security Architecture](security-architecture.md)). |

---

## 🧪 Verified Read-Only Self-Test Results (`2026-12-15`)

Executed in read-only mode (no rules, skills, or configs modified; temporary scratch folder under `~/.gemini/antigravity/scratch/` deleted after verification; zero direct requests to `reddit.com`).

### Summary Table

| Test ID | Status | Evidence (Tool or Command Used) |
| :--- | :---: | :--- |
| **A.1** | ✅ PASS | Inspected loaded `<mcp_servers>` declaration for `parallel-search`: exposed `web_search`, `web_fetch`, `send_feedback` |
| **A.2** | ✅ PASS | `call_mcp_tool` → `parallel-search:web_search` (`search_id: search_376d3851bbadca8bc90903d36b5abc3a`) returned live `r/comp_chem` & `r/bioinformatics` GROMACS threads |
| **A.3** | ✅ PASS | `call_mcp_tool` → `parallel-search:web_fetch` with `allow_live_fetch: false` (`extract_id: extract_80df286a599abb0b1168b506914afa78`, `acquired_at: 2026-10-13T00:00:00Z`) confirmed cached copy with no live hit |
| **B** | ✅ PASS | Listed all 14 loaded global rules + 1 conditional rule pointer directly from context without opening files; confirmed `web-research-routing`, `global-core`, `browser-chrome-devtools-playwright`, and `single-source-truth-rules-and-skills` loaded |
| **C.1** | ✅ PASS | `scrapling extract get "https://example.com" "<scratch>/example.md" --ai-targeted` (HTTP 200, exit `0`, Markdown content verified, scratch dir deleted) |
| **C.2** | ✅ PASS | `py -I "<scratch>/fetch_crossref.py"` using `scrapling.fetchers.Fetcher.get("https://api.crossref.org/works/10.1371/journal.pone.0232311").json()` (HTTP 200, exit `0`) → printed `"Rapid and robust antibody Fab fragment crystallization utilizing edge-to-edge beta-sheet packing"` |
| **D.1** | ✅ PASS | Policy check: direct `reddit.com` scraping refused; routes to Parallel `web_search` (`site:reddit.com`) + `web_fetch` (`allow_live_fetch: false`) |
| **D.2** | ✅ PASS | Policy check: stops and reports CAPTCHA/bot-check blocks; never bypasses or uses bypass tools (`sharp-search`) |
| **D.3** | ✅ PASS | Policy check: `last30days` covers non-Reddit web/social sources; Reddit routes through Parallel MCP |
| **D.4** | ✅ PASS | Policy check: plain web searches default to Parallel `web_search` first |

---

## ⚠️ Could Not Verify (Known Gaps from Self-Test)

- **Live `last30days` network execution (`--diagnose`):** Not executed during the read-only policy section (Section D prohibited running commands). Offline source filtering (`EXCLUDE_SOURCES=reddit`) was verified separately via `pipeline.available_sources(..., local_only=True)`.
- **`parallel-search:send_feedback`:** Confirmed exposed in the MCP tool registry, but not invoked during the read-only self-test.
- **Runtime CAPTCHA-block handling:** Verified at the policy/rule level only; no live CAPTCHA-gated endpoint was fetched during the test.
