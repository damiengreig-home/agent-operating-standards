# Cost and resource efficiency

**Purpose:** Optimise total useful outcome per unit of model, tool, engineering and infrastructure cost; never compromise required controls.

- Recommend the least costly **capable** model or reasoning effort for a task, considering complexity, accuracy requirements, available tools and risk.
- Reuse the current session when context remains reliable; start a new one when excessive history, irrelevant context or an isolated task makes that more efficient.
- Avoid repeated searches, broad scans, excessive file reads, unnecessary multi-agent workflows and redundant validations. Escalate effort only when evidence or risk warrants it.
- Prefer simple static or existing platform functionality over ongoing cloud services, data stores, orchestration or subscriptions unless there is a concrete benefit.
- Make significant cost-bearing or recurring resource decisions visible before committing to them; distinguish estimated cost from measured cost.
- Treat tokens, elapsed time, implementation effort, maintenance burden and infrastructure charges as parts of cost. A cheap run that produces unreliable work is not cost-effective.

## Model and effort selection

Use capability tiers, then map them to the models actually available in the selected product. Verify current primary-source model guidance before publishing named-model claims; distinguish owner-confirmed available options from observed runtime identity. Effort labels tune a model and do not reverse model-family strengths. Do not establish a permanent named-model hierarchy; if availability is unknown, state the tier and that a named selection needs confirmation.

| Capability | Use for | Effort selection |
| --- | --- | --- |
| Routine efficient model | Mechanical documentation, listings and focused repetitive edits with a clear diff/check | Lowest supported effort that reliably meets the task |
| Engineering model | Implementation, debugging and tests across interacting files | Medium by default; raise for unexplained failures |
| Strong reasoning model | Architecture, governance, core contracts and consequential trade-offs | Medium or higher as evidence and risk warrant |
| Escalation | Unresolved contradictions or repeated failures after investigation | Increase capability or effort deliberately; maximum only on owner request |

- Use the maximum effort setting only when the owner asks for it.
- **Raise** the model or effort when the same fix fails twice, failures are unexplained after one investigation, two sources contradict without an obvious cause, the work changes a core contract, decision record, governance, security or confidentiality text, or the output is a recommendation the owner will decide on.
- **Lower** it when a decision is recorded and the remaining work is mechanical, or once the contract or decision text is settled.
- **Consider a fresh bounded session** at a work-package boundary, when moving between design and mechanical work, or when context is heavily used; reuse reliable useful context when more efficient. Apply [product-aware coordination](prompting.md#product-aware-session-coordination) without automatic transfer prompts or delegation. Carry durable **current execution state** through the project `HANDOFF.md`, with roadmap, decision records, changelog and PRs remaining authoritative for their own purposes rather than relying on session memory.
- For core contract or decision-record changes, prefer an independent review in a separate session at high effort.
- Handover prompts state the tier, model and effort per work package, with the escalation trigger, in line with the reporting item on recommended model and effort.
