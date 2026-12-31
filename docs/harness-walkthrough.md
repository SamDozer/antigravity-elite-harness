[Back to the harness](../README.md)

# How a task moves through Antigravity

Suppose a user asks to speed up a calculation without changing its results. The first decision is what must stay the same. The last decision is what the evidence actually proves.

## 1. Understand the installed layers

```mermaid
flowchart TD
    A["Choose an installation profile"] --> B["Global core"]
    B --> C["Core skills"]
    C --> D{"What does the project need?"}
    D -->|Core| E["General engineering"]
    D -->|Frontend| F["UI and interaction skills"]
    D -->|Bio| G["Scientific and analysis skills"]
    D -->|Full| H["Both specializations"]
    I["Optional rules"] -.-> B
```

A profile controls which resources are available. It does not run all of them on each request. Check the [core rules](../rules/global-core.md) and the installed profile before assuming an optional workflow exists.

## 2. Open the right part of a skill

```mermaid
flowchart TD
    A["Question or suspected defect"] --> B["SKILL.md · check scope and exclusions"]
    B --> C{"What is missing?"}
    C -->|A criterion| D["references · read the relevant rule"]
    C -->|A starting point| E["assets · copy a template"]
    C -->|A measurement| F["scripts · inspect and run the check"]
    D --> G["Compare the evidence with the claim"]
    E --> G
    F --> G
```

For example, [audit-agent-run-evidence](../skills/core/audit-agent-run-evidence/SKILL.md) can check whether a claim has a supporting record. Read the underlying trace as well. A recorded test pass says nothing about cases the test never exercised.

## 3. Route by what might break

This is the suggested workflow from [the risk-based routing proposal](https://github.com/SamDozer/antigravity-elite-harness/pull/2). Check the installed core for the behavior on a particular machine.

```mermaid
flowchart TD
    A["Request"] --> B{"Read-only question?"}
    B -->|Yes| C["Spike · inspect evidence and answer"]
    B -->|No| D{"Could the change alter data, a contract or a conclusion?"}
    D -->|No| E["Bounded · make the focused change"]
    D -->|Yes| F["Architectural · define failures and recovery"]
    F --> G["Challenge the plan with a counterexample"]
    G --> H{"Scope and authorization settled?"}
    H -->|No| I["Resolve the open decision"]
    H -->|Yes| J["Implement and run regression checks"]
    E --> J
    J --> K["Exercise the actual runtime"]
    K --> L["Report evidence and gaps"]
```

A mechanical rename can span eight files. Changing a threshold can take one line and alter an entire study population. Ask which consequence the reviewer needs to challenge.

## 4. Give each person or agent a separate question

```mermaid
sequenceDiagram
    autonumber
    participant A as Architect
    participant D as Developer
    participant Q as QA engineer
    participant S as Scientific reviewer
    A->>D: Preserve eligibility and estimates
    D->>Q: Supply the reference and optimized runs
    Q->>Q: Compare masks, counts and boundary cases
    Q-->>D: Report mismatches with inputs
    D->>S: Supply verified calculations and assumptions
    S-->>A: State which claims remain justified
```

The [role matrix](../agents/ROLES_AND_BOUNDARIES.md) separates planning, editing and review. This sequence illustrates responsibilities. It does not guarantee that the host starts a separate agent. If checks disagree, investigate before accepting a speedup.

## 5. Decide what survives a session

```mermaid
flowchart TD
    A["Observed behavior"] --> B{"Evidence supports the claim?"}
    B -->|No| C["Keep the question open"]
    C --> D["Record what would distinguish the causes"]
    B -->|Yes| E["State the result and its limits"]
    D --> F{"Project writes authorized?"}
    E --> F
    F -->|No| G["Return findings only"]
    F -->|Yes| H["Save the decision and evidence reference"]
    H --> I["Next session checks whether it still applies"]
```

For long-running work, store a reproducible input, the expected result and a link to the relevant test. If logging or task tracking is enabled, verify that the record was actually written. Keep raw secrets and unpublished data out of logs.

## Optional engineering imports

[The optional import proposal](https://github.com/SamDozer/antigravity-elite-harness/pull/3) reads selected skills from a local Codex installation. It does not bundle them into the default profile. The example machine added 16 folders in isolation because codebase-design was already present. Preview on the target machine before applying.
