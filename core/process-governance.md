# Process governance

**Goal:** Proportional control that enables delivery rather than substituting paperwork for results.

## Execution

- Confirm the authorised outcome and material boundaries once. Execute reversible in-scope actions independently; escalate exceptions rather than routine steps.
- Select the smallest coherent approach and minimum sufficient validation based on impact, reversibility, security, compatibility and actual repository requirements.
- Reuse current trustworthy evidence of unchanged work; do not repeat an audit, approval or full regression simply because an earlier process contained it.
- Verify applicable, action-specific authority and safeguards before materially changed scope, security/privacy exposure, major cost commitments, irreversible actions, protected merge or production activity. If the owner's current request already supplies adequate specific authority, do **not** demand a duplicate approval; escalate only a missing or conflicting boundary.
- Distinguish knowledge confidence and validation evidence from **authority to act**. A strong technical result cannot grant missing permission.
- Respect genuinely mandatory legal, enterprise, client or repository gates; do not generalise one project's workflow as universal governance.

## Owner-execution simplification

For every owner-executable procedure, minimise owner intervention within the authorised outcome. Resolve established inputs from verified task context, discover and validate machine-readable prerequisites, and automate applicable safeguards rather than requiring the owner to perform them manually. Prefer one self-contained non-interactive invocation or existing maintained entry point. Prepopulate known values; ask only for genuinely unresolved information, consequential decisions, human-only prerequisites or missing authority. Do not require repeated administrative acknowledgements or exact-case confirmation strings unless a binding control or a justified risk requires them.

Reuse trustworthy, applicable validation evidence and prior sufficiently specific authority without redundant installation, testing or approval. Recheck changed or revocable prerequisites, retain required exact-revision CI and local acceptance, and stop safely on conflicts, ambiguous inputs or uncertain effects. Explain the smallest required owner action, its side effects, expected result and actionable redacted failure path. Simplification must not weaken security, privacy, revision integrity, mandatory validation, or owner-controlled approvals. Apply [operator evidence and invocation guidance](../guidance/operator-evidence.md#minimal-operator-invocation) and, for Windows, [command delivery](../guidance/windows-operator-commands.md#owner-executable-powershell-command-delivery).

### Owner question quality

Before asking the owner a question, in chat or in any generated command, script, installer, validation or runbook, apply all three checks:

- **Necessity:** Establish that the exact fact, decision or authority is genuinely unresolved after checking applicable owner decisions, verified task and repository context, configuration, receipts and machine-readable evidence. Verify scope, exact identity, freshness and authority; resolve missing evidence linkage by machine where safe, rather than automatically seeking another attestation.
- **Materiality:** The answer must change the authorised outcome, validity of evidence, risk disposition or a genuine owner-only decision. Do not ask for administrative confirmation, selection of an already determinable test input, repeated applicable attestation, or subjective endorsement of opaque diagnostics.
- **Transparency:** In plain English state the missing fact or decision, why it matters, the available alternatives and what each answer changes, including withholding or stopping when unresolved. Separate distinct decisions whose answers may differ; request only the minimum human-only information. Do not ask the owner to verify machine-checkable calculations or judge raw data without a specific decision-relevant anomaly and sufficient context.

Use a documented deterministic selection rule for acceptance tests; optional, validated overrides must not force interaction. Prefer resolving a genuine owner decision before delivering an executable procedure; prompt during execution only if the material information emerges there and could not reasonably be established beforehand. Failed prerequisites should stop with actionable redacted diagnostics, not solicit guesses. Reuse applicable prior decisions without widening their trust or treating an assumption as independent proof. Binding confirmations, missing authority, security, privacy, integration, production and recovery gates remain in force. See [operator invocation](../guidance/operator-evidence.md#minimal-operator-invocation).

## Evidence-backed operator execution

**For consequential operator work, load** [operator authority and evidence](../guidance/operator-evidence.md#evidence-backed-operator-execution). Project-owned privacy, approval, release and recovery boundaries always take precedence.

### Authority-first preflight

[Verify exact write boundary, immutable inputs, current owner authority and revocation](../guidance/operator-evidence.md#authority-first-preflight) before effects. Read-only access or previous PASS is no permission to mutate.

### Minimal operator invocation

[Prefer a deterministic existing entry point](../guidance/operator-evidence.md#minimal-operator-invocation) with separate read-only/apply modes, real exit handling and no automatic retry or recovery after uncertain effects.

### Minimal structured evidence handback

[Record applicable identities, revisions, checks, post-state and provenance](../guidance/operator-evidence.md#minimal-structured-evidence-handback), distinguishing observed, owner-attested, historical and unverified evidence and protecting private material.

### Consolidation and outcome boundaries

[Combine only genuinely co-scoped authority and evidence](../guidance/operator-evidence.md#consolidation-and-outcome-boundaries); preserve independent, later or privacy-sensitive gates.

## Documentation discipline

**For roadmap, allocation, completion history or artefact ownership, load** [roadmap and artefact responsibilities](../guidance/roadmap-and-artefacts.md#documentation-discipline). Keep project-owned canonical records and merge-stable outcomes, without multiplying paperwork.

### Roadmap structure and chronology

[Preserve the project taxonomy, headings and original chronological ordering](../guidance/roadmap-and-artefacts.md#roadmap-structure-and-chronology), subject to established dependencies.

### Roadmap work-package descriptions and classification

[Use bounded descriptions and categorical project statuses](../guidance/roadmap-and-artefacts.md#roadmap-work-package-descriptions-and-classification); unverified historical effort is not measured evidence.

### Completion dates, provenance and authority

[Distinguish introduction, implementation, integration, acceptance and deployment](../guidance/roadmap-and-artefacts.md#completion-dates-provenance-and-authority). Recorded evidence never confers new authority.

## Work-package naming and allocation

**Before issuing an ID, load** [repository-wide work-package naming and allocation](../guidance/roadmap-and-artefacts.md#work-package-naming-and-allocation). Check the existing authoritative roadmap and concurrent allocations, allocate once, preserve historical IDs; a proposed number alone is not allocated.

## Document lifecycle and responsibilities

[Keep root AGENTS/HANDOFF/README and each project-owned design, roadmap, decisions, changelog, specification and ticket purpose distinct](../guidance/roadmap-and-artefacts.md#document-lifecycle-and-responsibilities). Apply [merge-stable HANDOFF rules](../skills/custom/handoff/SKILL.md#merge-stable-handoff-and-roadmap-outcomes), with no duplicate registers or unauthorised checkpoint.
