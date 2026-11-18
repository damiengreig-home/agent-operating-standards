# Optional reusable skills

A shared skill is justified only when a repeatable, tool-supported procedure is useful across multiple unrelated projects and is not already maintained effectively elsewhere.

The initial foundation contained no shared skills. [`handoff/`](handoff/SKILL.md) is the first user-generic skill: it creates, reconciles and refreshes project-owned `HANDOFF.md` execution checkpoints from a versioned template. The core requires context discovery and appropriately timed checkpoints; the skill supplies the detailed procedure only when relevant.

This `handoff` skill owns **repository checkpoint maintenance**, not chat session orchestration. [Canonical reporting](../core/reporting.md#required-completion-report-every-prompt) separately requires a six-part report and an explicit **reuse versus new master-managed child (or no further session)** decision at every prompt. Owner-requested handover and handback are distinct and never emitted automatically.

Skill discovery is provider-specific and **not** guaranteed by a Markdown link. Verify an installed client's discovery, invocation and write-back behaviour before claiming multi-provider acceptance. Do not copy this skill into every repository merely to simulate universal loading.

Specialist dbt, data-platform, observability, website and editorial skills remain with their owning projects. Discover and load contextually, not universally. Duplicates alone are not inclusion evidence.

Externally maintained engineering skills (initially `obra/superpowers`) are referenced through the [external skill integration guidance](../guidance/external-skills.md), not copied into this directory. Discover/invoke only compatible, applicable skills in an authorised provider environment; use the documented read-only local Git fallback when native discovery is unavailable. The AOS engineering practices do not require installation or network access.
