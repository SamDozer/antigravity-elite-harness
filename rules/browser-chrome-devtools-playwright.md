# Global Rule — Chrome DevTools & Playwright Browser Automation

## Core Mandate
Whenever a task requires **scraping in Chrome, inspecting live browser state, reading authenticated/session data in Chrome, or automating/debugging web pages**, **ALWAYS** use the **`chrome-devtools`** MCP server (`chrome-devtools-mcp`) alongside **`playwright`** MCP:

- **Use `chrome-devtools` MCP (`chrome-devtools-mcp`)** when:
  - Inspecting or scraping content from a live Chrome instance (including authenticated sessions/user data via `--autoConnect` or `--browserUrl http://127.0.0.1:9222` when enabled).
  - Capturing real-time DOM snapshots, computed styles, network requests/responses (XHR/Fetch payloads), console logs, or JavaScript errors.
  - Running performance traces, memory checks, or Lighthouse audits.
- **Use `playwright` MCP (`@executeautomation/playwright-mcp-server`)** alongside `chrome-devtools` when:
  - Driving scripted multi-step UI workflows, form submissions, multi-viewport visual/responsive QA, or clean headless browser sessions.
- **Use `scrapling`** for fast, non-authenticated HTTP/static scraping where a full Chrome/Playwright browser session is unnecessary.

## Safety & Boundaries
- Never exfiltrate cookies, session tokens, or credentials from browser profiles into logs, code, or external endpoints.
- Never use browser automation to bypass CAPTCHAs, anti-bot gates, or access controls.
