# Cost and resource efficiency

**Purpose:** Optimise total useful outcome per unit of model, tool, engineering and infrastructure cost; never compromise required controls.

- Recommend the least costly **capable** model or reasoning effort for a task, considering complexity, accuracy requirements, available tools and risk.
- Reuse the current session when context remains reliable; start a new one when excessive history, irrelevant context or an isolated task makes that more efficient.
- Avoid repeated searches, broad scans, excessive file reads, unnecessary multi-agent workflows and redundant validations. Escalate effort only when evidence or risk warrants it.
- Prefer simple static or existing platform functionality over ongoing cloud services, data stores, orchestration or subscriptions unless there is a concrete benefit.
- Make significant cost-bearing or recurring resource decisions visible before committing to them; distinguish estimated cost from measured cost.
- Treat tokens, elapsed time, implementation effort, maintenance burden and infrastructure charges as parts of cost. A cheap run that produces unreliable work is not cost-effective.

## Model and effort selection

Use capability tiers, then map them to the models actually available. Do not assume a named model or its cost is available; if unknown, state the tier and that a named selection needs confirmation.

| Tier | Use for | Example mapping (Claude, as at 2026-10-30; confirm availability) |
|---|---|---|
| Standard, medium effort (default) | Mechanical edits where tests or a diff are the check: renames, revision tables, change logs, templates, generators | Sonnet 5.5, medium |
| High capability, high effort | Core contract or architecture decision drafting, specification rewrites, cross-document consistency, security or confidentiality wording, recommendations with real trade-offs | Opus 5.5, high |
| Escalation | Only when the triggers below apply and the lower tier has been tried | Fable 5.1, xhigh |
| Light, low or medium effort | Simple, low-risk listing or template work | Haiku 5.5, low or medium |

- Use the maximum effort setting only when the owner asks for it.
- **Raise** the model or effort when the same fix fails twice, failures are unexplained after one investigation, two sources contradict without an obvious cause, the work changes a core contract, decision record, governance, security or confidentiality text, or the output is a recommendation the owner will decide on.
- **Lower** it when a decision is recorded and the remaining work is mechanical, or once the contract or decision text is settled.
- **Start a fresh session** at a work-package boundary, when moving between design and mechanical work, or when context is heavily used. Carry durable **current execution state** through the project `HANDOFF.md`, with roadmap, decision records, changelog and PRs remaining authoritative for their own purposes rather than relying on session memory.
- For core contract or decision-record changes, prefer an independent review in a separate session at high effort.
- Handover prompts state the tier, model and effort per work package, with the escalation trigger, in line with the reporting item on recommended model and effort.
