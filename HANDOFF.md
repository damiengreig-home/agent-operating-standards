# Project handoff

> Template version: 2.1
> Context-rich, source-controlled operational context. Not an authority grant, permanent Git-state assertion, or substitute for live verification.
> A terminal handoff must remain accurate across the PR that publishes it: its own PR's pending status belongs in PR metadata and owner reporting, not here.

## Project context

- **Purpose / current capabilities:** `agent-operating-standards` maintains provider-neutral, user-generic operating preferences for AI development agents. [`core/operating-principles.md`](core/operating-principles.md) indexes eleven canonical themes. Project architectures, specialist skills, client governance, privacy controls and deployment authorities remain project-owned.
- **Architecture / operating model:** Native provider configuration references the shared operating entry point; linked instructions must be explicitly accessed as supported by the client. The optional [handoff skill](skills/handoff/SKILL.md) and [template](skills/handoff/references/HANDOFF.template.md) supply a context-rich, source-controlled execution checkpoint. The canonical layout keeps `AGENTS.md`, `HANDOFF.md`, and `README.md` at root; `docs/ROADMAP.md`, `docs/DECISIONS.md`, and `docs/CHANGELOG.md` own planning, decisions and material history respectively. The owner-facing six-part report remains in [`core/reporting.md`](core/reporting.md).
- **Consequential constraints:** Actual provider and project instruction precedence, Git permissions, owner-controlled merges, sensitive information rules and release boundaries remain binding. The skill does not grant permissions, import files automatically or replace authoritative design and governance. Selective source reading reduces unnecessary context, but not mandatory checks.
- **Maturity and provider evidence:** Standards [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8) merged. The first consuming-repository pilot in `dbt-agentic-framework` merged [PR #3](https://github.com/damiengreig-home/dbt-agentic-framework/pull/3), [PR #4](https://github.com/damiengreig-home/dbt-agentic-framework/pull/4) and [PR #5](https://github.com/damiengreig-home/dbt-agentic-framework/pull/5). Codex and Copilot independently demonstrated contextual resumption, stale-state reconciliation and correct terminal reasoning in read-only sessions. Automatic skill discovery and same-context transfer were not demonstrated. The owner-supplied independent post-PR-#5 read-only acceptance check was reported PASS on 2026-11-03.
- **Sources:** [`docs/DESIGN.md`](docs/DESIGN.md), [`DECISIONS.md`](docs/DECISIONS.md), [`ROADMAP.md`](docs/ROADMAP.md), and linked verified PRs. This is a curated operational summary, not a duplicate change history.

## Current execution state

- **Repository:** `damiengreig-home/agent-operating-standards`
- **Historical baseline:** GitHub `main@1e6af284aef3db171eef83563c8aeefe1074c9b3`, verified 2026-11-13 (Australia/Perth) before AOS-OPS-006. This is not a permanent HEAD assertion or verification of the owner's Windows working tree.
- **Last completed technical scope:** `AOS-OPS-006 | Evidence-Aware External-System Diagnostics`.
- **Status:** `no-active-work` for completed AOS-OPS-006 documentation implementation. Review, CI, integration and owner acceptance must be verified from live Git/PR evidence, not this terminal checkpoint.
- **Boundaries:** Documentation-only AOS change. No consuming repository, provider adapter, external service, account configuration, production resource, executable diagnostic, mandatory evidence schema or merge authority was changed.

## Completed and verified

- **Delivered outcome:** [Knowledge and evidence](core/knowledge-evidence.md#interpreting-external-system-evidence) now distinguishes illustrative lifecycle states, scope, event/report/observation times, competing causal hypotheses and minimal evidence requests. [Process governance](core/process-governance.md#authority-first-preflight) distinguishes live non-mutating checks from externally consequential submissions and changes without repeating existing approvals. Existing provenance, reporting and eleven-theme authority boundaries remain intact.
- **Documentation:** [Roadmap allocation](docs/ROADMAP.md) and [change history](docs/CHANGELOG.md) record AOS-OPS-006. A generic diagnostic skill is deferred pending demonstrated unrelated-system reuse; the possible AOS-SKL-007 is not allocated. No mandatory register or redundant owner decision is introduced.
- **Validation and limits:** Eleven focused source assertions passed, including tabletop interpretations of the five required scenarios (search discovery, asynchronous processing, mixed infrastructure evidence, submission authority and smallest owner evidence). These checks establish wording coverage only. No independent agent-client behavioural execution or live third-party diagnostic was performed.

## Remaining work and dependencies

- **Remaining in completed implementation scope:** None.
- **Blockers:** None for AOS documentation implementation.
- **Separately gated work:** Any independent consuming-client behaviour test, new diagnostic skill, website/SEO change, external submission, account mutation or production operation requires separate scope and relevant authority. No skill creation or consuming-repository rollout is implied.

## Consequential decisions and authority

- **Preserve:** Existing [work-package allocation](docs/DECISIONS.md), proportionate evidence, least-privilege and owner merge rules. No new substantive owner decision is created by these domain-neutral clarifications.
- **Questions for owner in completed implementation scope:** None.
- **Permission:** This handoff records context, not a new grant of Git, AWS, merge, publication or production authority.

## Git, PR and acceptance state

- **Historically verified merge:** AOS-OPS-005 [PR #17](https://github.com/damiengreig-home/agent-operating-standards/pull/17) merged on 2026-11-10. Earlier verified provider pilot and AOS adoption outcomes remain linked in project context.
- **Mutable state:** Check live HEAD, PR, checks, local worktree when accessible and owner acceptance at resumption. Never treat this snapshot as proof of the administrative status of the PR carrying it.
- **Evidence limitations:** GitHub remote state was read; the owner's local Windows checkout, independent agent-client behaviour and live external-system operation were not observed in this documentation session.

## Resumption instructions

- **Next authorised AOS-OPS-006 implementation action:** None.
- **Verification:** Read [AGENTS.md](AGENTS.md) and this handoff; reconcile with live Git/PR state and refer to the relevant canonical core theme before a new task. Do not open another handoff-only PR following integration.
- **Other work:** Begin a new work package only under its separately established scope. A proposed diagnostic skill is not allocated, and read-only diagnostics never confer authority for third-party submissions.
- **Recommended model:** GPT-6 Medium for routine integration; High for a material cross-system causality, evidence-provenance or external-action authority conflict.
- **Closure:** Preserve `no-active-work` without transient PR review language.

## Execution checkpoints (optional, newest first)

- None. Current scope, authoritative records and historical project context provide adequate resumption without another PR chronology.

## Authoritative references

- **AGENTS:** [AGENTS.md](AGENTS.md)
- **ROADMAP:** [ROADMAP.md](docs/ROADMAP.md)
- **DECISIONS:** [DECISIONS.md](docs/DECISIONS.md)
- **CHANGELOG:** [CHANGELOG.md](docs/CHANGELOG.md)
- **Design / specifications / evidence:** [`docs/DESIGN.md`](docs/DESIGN.md), [`core/reporting.md`](core/reporting.md), [`skills/handoff/SKILL.md`](skills/handoff/SKILL.md).
