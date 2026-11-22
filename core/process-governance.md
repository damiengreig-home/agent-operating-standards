# Process governance

**Goal:** Proportional control that enables delivery rather than substituting paperwork for results.

## Execution

- Confirm the authorised outcome and material boundaries once. Execute reversible in-scope actions independently; escalate exceptions rather than routine steps.
- Select the smallest coherent approach and minimum sufficient validation based on impact, reversibility, security, compatibility and actual repository requirements.
- Reuse current trustworthy evidence of unchanged work; do not repeat an audit, approval or full regression simply because an earlier process contained it.
- Verify applicable, action-specific authority and safeguards before materially changed scope, security/privacy exposure, major cost commitments, irreversible actions, protected merge or production activity. If the owner's current request already supplies adequate specific authority, do **not** demand a duplicate approval; escalate only a missing or conflicting boundary.
- Distinguish knowledge confidence and validation evidence from **authority to act**. A strong technical result cannot grant missing permission.
- Respect genuinely mandatory legal, enterprise, client or repository gates; do not generalise one project's workflow as universal governance.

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

The operational evidence handback above is an operation-level outcome and provenance reference, **not** a session transfer prompt. Keep it distinct from the [source-controlled checkpoint](../skills/custom/handoff/SKILL.md) and the [six-part completion report](reporting.md#required-completion-report-every-prompt). Dedicated handover/handback prompts require an explicit owner request in every product; [master/child coordination](prompting.md#product-aware-session-coordination) applies only to the owner’s explicitly used ChatGPT Web construct.

## Documentation discipline

- Preserve project decisions and necessary traceability, but do not generate registers, stage gates, sign-offs or duplicate artifacts for minor tasks without operational benefit.
- Maintain a decision log only for meaningful owner choices and change history only for substantive document evolution when the project maintains these artefacts.
- Report blockers with the minimal unresolved decision and a practical recommendation. Avoid repeated rounds of questions about already settled matters.

### Roadmap structure and chronology

- Put document-wide definitions, planning conventions and policies before workstream-specific material. Maintain coherent Markdown heading levels and numbering (where used), terminology, spacing, section boundaries and working internal links.
- For presentation, prefer ordering work packages and dated additions by their original introduction date or established planning-baseline date; break same-date ties by dependencies, then stable identifiers where useful. Keep consolidated tables and detailed descriptions in compatible order, including dated continuations to established workstreams. Updating a package does not reset its introduction date.
- Distinguish **workstreams** (related delivery focus) from **work packages** (bounded outcomes) and from locally defined phases, version groupings or other planning constructs. These are defaults, not grounds to rename an approved project taxonomy or override its dependency-driven delivery sequence.

### Roadmap work-package descriptions and classification

- Where detailed work packages are useful, describe each consistently using the relevant subset of **objectives, deliverables, dependencies, unlocks, relative cost, effort, primary risk and exit criteria**. Apply the repository's existing format and level of detail; none of these fields, or a fixed roadmap table, is universally mandatory.
- Define and use a consistent **project-owned lifecycle status vocabulary**. Keep categorical status separate from explanatory completion notes, evidence and limitations. Represent partially completed scopes, deferred activities and incomplete exit criteria truthfully, even when some related stages have passed.
- Where **priority, effort or relative-cost categories** are used, define their local scales and keep category fields categorical, with rationale in a separate note. Do not turn an unverified retrospective effort estimate into a measured duration, or a newly assigned historical priority into evidence of an earlier decision; qualify such classifications as provisional assumptions.

### Completion dates, provenance and authority

- Differentiate **introduction**, **technical implementation**, **PR integration**, **owner acceptance** and **deployment** dates. Define which milestone any roadmap completion-date field means; one date does not establish the other stages.
- Use Git commits, merged PRs and other authoritative records to substantiate the milestones they actually show. Where material, record the source, event-time basis and time zone; leave dates unknown when evidence is insufficient rather than inventing or inferring completion. A merged PR alone does not establish separate acceptance, execution or release.
- Preserve earlier historical evidence with its original provenance and scope. An existing historical PASS is not a newly performed check. Prefer links to authoritative acceptance or execution records over embedding transcripts or duplicating approval evidence.
- Keep roadmap outcomes **merge-stable**, rather than mirroring live PR review status; continue to distinguish implemented, validated, integrated, accepted and deployed states. Apply the existing [merge-stable HANDOFF and ROADMAP rule](../skills/custom/handoff/SKILL.md#merge-stable-handoff-and-roadmap-outcomes) without copying its procedures. Roadmap maintenance itself confers no implementation, merge, publication or deployment authority.

## Work-package naming and allocation

For **newly defined, repository-owned work packages**, use `REPO-STREAM-NNN` as a stable identifier and pair it with a concise outcome-oriented title: `SDW-SC-014 | Integrate governed site-content modules` (illustrative, not an allocation). A work package is a bounded outcome, not every task, GitHub issue, branch or PR. Repository-specific contracts and existing identifiers remain valid.

- **`REPO`:** Uppercase initials from each hyphen-separated word of the canonical repository name, for example `agent-operating-standards` → `AOS`, `signal-distilled-website` → `SDW`, and `dbt-agentic-framework` → `DAF`. If initials collide or are materially ambiguous, choose and document one distinct override in that repository's existing authoritative planning source; do not change previously assigned IDs.
- **`STREAM`:** A short uppercase workstream abbreviation, normally two to four letters, for example `GOV`, `SC` or `PIL`. Define its meaning in the repository's existing roadmap or work tracker. Do not impose a central taxonomy across unrelated projects.
- **`NNN`:** One repository-wide increasing sequence across **all** workstreams, starting at `001` and zero-padded to at least three digits. Never reset it per stream or reuse gaps, cancelled packages or retired IDs. Continue to `1000` and beyond if required rather than wrap or recycle.

**Allocate once at definition:** Consult the repository's **single existing authoritative** roadmap or work tracker, plus relevant pending allocations and concurrent work, before reserving the next unused sequence number. Record the ID, workstream meaning and intended outcome there, or in its established linked work-item record. If allocation conflicts are discovered, reconcile them **before** the identifiers are used in PRs or handovers. Do not treat GitHub issue/PR numbers as the package sequence, create another mandatory register or infer an ID solely from a branch name. If there is no established allocation source, agree which existing planning surface will own allocations before issuing multiple IDs.

**Preserve references:** Once allocated, an identifier is immutable, including after a repository rename, workstream reclassification or completion. Record any updated classification separately and keep a reference to the original owning repository when necessary. Substantially new or split deliverables receive new identifiers linked to their predecessors. Grandfather historical codes such as `SC-05` or `PIL-02`: do not backfill, renumber or retrospectively rename documents and branches solely to apply this convention.

Use `ID | Outcome` in new work-package briefs and, where useful, in the roadmap, PR title, `HANDOFF.md`, completion reporting and evidence links. Respect each repository's established branch and file naming requirements; no mandatory rename or new file per package is implied. For a multi-repository initiative, retain its programme identifier separately and allocate **one repository-specific ID per genuine repository-owned package** from each repository's own sequence; link those packages explicitly without implying cross-repository write authority.

## Document lifecycle and responsibilities

**Expected contributor documentation layout:** Keep `AGENTS.md` (repository instructions), `HANDOFF.md` (cross-session operational context) and `README.md` (human-facing entry point) at the **repository root**. Prefer the authoritative `ROADMAP.md` (delivery), `DECISIONS.md` (accepted substantive decisions) and `CHANGELOG.md` (material history) under **`docs/`**. A project with established, appropriately located names such as `decision-register.md` or `CHANGE_HISTORY.md` may retain them; `dbt-agentic-framework` retains its Changie-generated `.agents/meta/CHANGELOG.md`. At initial adoption, identify existing records and references, move only when justified, and repair links, imports, scripts and tests. Do not create empty or duplicate registers, rewrite established history, impose this contributor layout on client-engagement governance, or add approval gates. Preserve actual provider, project and client authority.

Organise durable artefacts by purpose and maintain traceability from design to roadmap priorities and dependencies, then to scoped tasks/actions, then to implementation outcomes, decisions, change history and acceptance evidence. The roadmap records delivery status, not detailed execution transcripts.

- **Agent instructions (`AGENTS.md`):** Repository bootstrap, local constraints and navigation to its authoritative project records; not a duplicate of the personal core.
- **Handoff (`HANDOFF.md`):** Source-controlled, **context-rich operational checkpoint**: the project context relevant to future execution, current or last completed scope, verified completion, remaining work, authority boundaries and safe resumption. The checkpoint remains useful in a terminal **no-active-work** state; it is neither deleted nor padded with speculative tasks. Retain only consequential past execution context, not a second changelog. Refresh at meaningful checkpoints via the shared `handoff` skill when available; link to authoritative records rather than copying them. A handoff neither confers permissions nor replaces owner-facing reporting.
- **Design / architecture:** Intent, constraints, contract authority and approved structural direction. Approved design and decision records retain authority; proposed decisions in a skill-generated specification do not acquire approval. Incorporate approved structural changes where appropriate, rather than automatically appending an entire feature specification to whole-system design.
- **Roadmap:** Programme/work-package status, priorities, dependencies, authority and package exit gates. A work package is a bounded outcome and need not be an atomic execution ticket. Link out to specifications, decisions, implementation and evidence; do not duplicate their ledgers or detailed test logs.
- **Specification:** A bounded problem, user outcomes, scope and test strategy. Distinguish approved constraints from proposed decisions and retain their original authority/evidence provenance.
- **Tickets, tasks and actions:** Executable slices, implementation steps and task-level acceptance, traceable to the package/specification where available. Create tickets as work becomes actionable; do not retrospectively generate tickets for completed history. Reuse existing issues, PRs or implementation controls and project-owned locations rather than creating redundant records.
- **Decision register:** Compact index of material decisions, their statuses and owning authority. **Decision log / ADR:** Chosen approach, alternatives where material, rationale, consequences and approval status; include links to supporting evidence rather than duplicating it.
- **Implementation evidence:** Verifiable test, deployment, security, operational and acceptance outcomes, including environment/version, date, provenance, limitations and references. Separate observed results from unverified claims and from permission to act.
- **Change history:** Chronological summary of substantive repository or product changes, cross-linked to tasks/PRs, decisions and acceptance evidence; retain historical corrections without turning the history into a full evidence transcript.
- **Operator/runbook documentation:** Repeatable procedures and recovery/troubleshooting guidance, not a chronological session diary.

Beyond the canonical root entry and docs-owned governance records, repositories choose their own project-specific path names and nesting; do not mandate a universal file per task or duplicate a record in several locations. Prefer relative links, durable receipts where needed and minimum sufficient documentation. When migrating records, preserve approvals, provenance and historical context, and audit affected links.

Prefer **one planning workflow per activity**. Reuse accepted plans and project-selected record locations where supported; apply compatible engineering practices without running overlapping end-to-end plugin lifecycles. Cross-link the owning records instead of duplicating status, decision or implementation-plan ledgers. These boundaries preserve established project layouts and stricter controls; they impose no new mandatory file set or shared register across consuming projects.
