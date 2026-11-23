# Optional reusable skills

A shared skill is justified only when a repeatable, tool-supported procedure is useful across multiple unrelated projects and is not already maintained effectively elsewhere.

## Directory ownership

| Location | Ownership | Update authority |
| --- | --- | --- |
| [`custom/`](custom/handoff/SKILL.md) | AOS-owned, authored and maintained in this repository | Normal owner-reviewed AOS changes |
| [`softaworks/agent-toolkit/`](../docs/SOFTAWORKS-SKILLS-SYNC.md) | Selected, upstream-authored third-party skills | Imported snapshots proposed through a PR; owner reviews before merge |

The [`custom/handoff/`](custom/handoff/SKILL.md) skill creates, reconciles and refreshes project-owned `HANDOFF.md` checkpoints from its [template](custom/handoff/references/HANDOFF.template.md). This skill owns **repository checkpoint maintenance**, not chat session orchestration. [Canonical reporting](../core/reporting.md#required-completion-report-every-prompt) separately requires a plain-English opening, six-part report and a justified session recommendation; handover and handback are generated only when the owner requests them.

The [`custom/session-transfer/`](custom/session-transfer/SKILL.md) skill creates **owner-requested content only**, using independently versioned [handover](custom/session-transfer/references/HANDOVER.template.md) and [handback](custom/session-transfer/references/HANDBACK.template.md) templates. It does not refresh `HANDOFF.md`, dispatch agents or establish native skill invocation; source and synthetic test evidence remain distinct from client acceptance.

Externally maintained engineering skills (including `obra/superpowers`) remain governed by [external skill integration guidance](../guidance/external-skills.md). The selective softaworks import is a specific, owner-authorised exception to the previous reference-only default. It does not vendor the entire toolkit or grant an imported skill new authority.

The softaworks snapshot is **not** an AOS-authored or approved instruction. The import process retains the selected upstream source and licence, but each upstream revision and its executable/transitive content still require review. No external skill, hook or helper is executed during sync. Provider-specific skill discovery is **not guaranteed** by storing it under `skills/` or linking to it; test actual native loading and invocation separately before claiming acceptance.

Domain-specific dbt, data-platform, observability, website and editorial skills remain with their owning projects. Discover and load contextually rather than universally. Do not copy custom or imported skill trees into every downstream repository merely to simulate universal loading.

**Separate validation boundary (AOS-GOV-025):** The generated softaworks snapshot is upstream-owned source, not AOS-authored Markdown. Its [dedicated structural and integrity check](../docs/SOFTAWORKS-SKILLS-SYNC.md#imported-snapshot-validation-and-review-gates) verifies the selection, upstream metadata, exact file hashes, required skill YAML and absence of symlinks. AOS-authored files retain the complete strict editorial and PowerShell checks. Owner review assesses imported broken links and provider-specific instructions; no source is automatically executed or approved.

**AOS-GOV-026 dependency closure:** Sync now creates a [reviewable dependency inventory](../docs/SOFTAWORKS-SKILLS-SYNC.md#upstream-only-dependency-audit-aos-gov-026) from explicit relative references within the downloaded upstream checkout. It rejects existing but unselected upstream dependencies, reports files absent from the original repository, and does not auto-select additional skills or download other repositories. Third-party source authority and review requirements remain unchanged.
