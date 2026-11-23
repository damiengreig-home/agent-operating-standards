# Operator authority and evidence

**Load when:** A consequential operator procedure, external-system diagnostic, execution receipt, release/recovery proposal or evidence handback is being prepared. Mandatory [process governance](../core/process-governance.md#evidence-backed-operator-execution) links to this procedure. No authority is granted by this guide.

## Evidence-backed operator execution

These are cross-project operator defaults, not a new release controller, evidence schema or delegation of project-owned authority. Discover and obey the consuming repository's source, privacy, security, approval, validation, promotion, release and recovery contracts before composing its existing procedures.

### Authority-first preflight

- Establish the **one writable repository**, intended outcome, exact permitted changed-file inventory and any read-only reference repositories. A multi-repository programme does not transfer write authority between child work packages.
- Bind material immutable inputs to their actual revisions, hashes and destination before-state as required by the local contract. Identify the applicable owner decision and its exact scope, including distinct editorial, disclosure, transfer, protected-merge, production and recovery authorities where they exist.
- Recheck revocable or time-sensitive prerequisites immediately before the relevant operation, including applicable revocations, destination drift and current execution permission. An earlier PASS or recorded approval is not a current-state check. Do not seek an additional approval when the genuine existing decision already covers the exact action.
- Separate reading historical records, live non-mutating checks, external submission or reprocessing requests, configuration changes and production mutations. A diagnostic interface or read-only **repository** assignment does not authorise an externally consequential submission. Check action-specific authority and likely side effects before execution, without repeating an existing sufficiently specific approval. A successful test, generated command, candidate package, evidence receipt or approved PR never expands authority.

### Minimal operator invocation

Prefer a **single documented, deterministic entry point per coherent operator operation**, composing the repository's existing authoritative checks rather than requiring an owner to reconstruct a long command sequence. Reuse an existing entry point when suitable. This is a preference, not a universal executable or permission to combine independent owner decisions.

Keep preview/read-only and mutating modes unmistakably distinct; validate scope and pinned inputs before effects; return real failure output, exit status and the last confirmed step. Preserve the repository's project-specific checks and immutable artefact contracts. Never automatically retry, restore, roll back, clean up or dispatch production after an interrupted or uncertain mutation. Stop, retain evidence and obtain the separately required decision.

### Minimal structured evidence handback

For consequential workflows, produce **one concise, inspectable operational evidence envelope**, in the existing project-owned format where available. Include as applicable:

- Work-package ID, intended outcome, repository, operation/mode and exact write boundary.
- Pinned source and destination identities, version/commit, before-state, plan/candidate digest and allowed changed-file inventory.
- Genuine owner authority references and scope, including revocation or other freshness checks and their observation times.
- Actual checks, tool/command or workflow identity, execution time, result/exit status and confirmed post-state.
- Resulting revision, hashes, evidence/receipt references, confidentiality location, limitations, failed step and next safe action or outstanding owner decision.

Label evidence **observed** only when the agent actually inspected or ran the named source/check, with its time and scope; **owner-attested** when the owner reports the result without independent verification; **historical** when genuine earlier evidence is reused with its original provenance and applicability; and **unverified** when the primary evidence is unavailable or not checked. An inaccessible claimed PASS remains an unverified historical claim, not a fresh PASS. Do not invent approval timestamps, duplicate immutable inventories, publish private evidence into a public repository or impose one universal JSON schema. Link to authoritative records rather than copying sensitive or repeated detail.

### Consolidation and outcome boundaries

Prefer **one coherent evidence-and-authority PR** when all required decisions and evidence genuinely exist before the same final review and the repository's exact scope permits them. One review interaction may express several distinct sufficiently identified owner decisions, but do not conflate their legal or operational meaning. Retain separate steps or PRs when evidence can exist only after execution, a plan is frozen, a private/public boundary requires isolation, an owner decision is later or independent, or an exact changed-file inventory excludes additional documentation. In particular, do not add `HANDOFF.md` solely to satisfy a routine checkpoint when the approved inventory forbids it.

Classify the real outcome as **ready for owner decision**, **blocked prerequisite**, **incomplete or uncertain partial execution**, **unverified evidence**, **executed and verified**, or **awaiting owner-controlled external action**; retain project-owned status names when equivalent. These classifications describe evidence, not permission to proceed. Preserve previous failures, interrupted attempts and immutable plans; never rewrite them to manufacture a consolidated success.

The operational evidence handback above is an operation-level outcome and provenance reference, **not** a session transfer prompt. Keep it distinct from the [source-controlled checkpoint](../skills/custom/handoff/SKILL.md) and the [six-part completion report](../core/reporting.md#required-completion-report-every-prompt). Dedicated handover/handback prompts require an explicit owner request in every product; [master/child coordination](../core/prompting.md#product-aware-session-coordination) applies only to the owner’s explicitly used ChatGPT Web construct.

