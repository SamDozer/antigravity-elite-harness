---
name: ctx-doctor
description: "Use when checking that context-mode is installed and working as a diagnostic table. Do NOT use when checking context savings statistics (use ctx-stats) or upgrading context-mode (use ctx-upgrade)."
disable-model-invocation: true
source_repo: mksglu/context-mode
license: Elastic-2.0
---

Call the `ctx_doctor` tool and show its table to the user unchanged. If a row failed, list the fixes it names, in order.
