---
name: ctx-upgrade
description: "Use when updating context-mode to the latest release. Do NOT use when only checking diagnostics (use ctx-doctor) or viewing savings stats (use ctx-stats)."
disable-model-invocation: true
source_repo: mksglu/context-mode
license: Elastic-2.0
---

Call the `ctx_upgrade` tool and show its table to the user. Then call `ctx_doctor` and show its table. If a restart is needed, say so in one sentence.
