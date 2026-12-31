---
trigger: model_decision
description: "Use for complex feature design, difficult debugging, or explicit requests for Superpowers."
---

# Engineering workflow

Apply the risk assessment in global-core.md. Answer questions directly. Keep bounded changes focused. Respect plan-only requests and existing approvals.

1. **Design.** Use brainstorming for material ambiguity. Identify affected contracts, success criteria and failure modes. Ask only about unresolved decisions.
2. **Plan.** For consequential changes, use writing-plans to pair each step with a check. Obtain any required approval. Have a reviewer challenge the riskiest assumption where available.
3. **Test.** For behavior changes, reproduce the problem with a failing regression when feasible. Confirm why it fails. Implement the smallest complete change, rerun the test and refactor with tests green. If reproduction requires an unavailable runtime, document the limitation and check what is possible. Preserve existing work.
4. **Debug.** Trace the failure to its cause. Change the hypothesis when evidence contradicts it. After three attempts with the same failure, use break-ai-fix-loops or change strategy.
5. **Verify.** Exercise the real user path and a neighboring case. For scientific work, separately assess the statistical procedure and supported claim. Report actual observations and gaps.
