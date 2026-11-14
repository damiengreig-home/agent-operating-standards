# Personal operating principles — canonical entry point

**Status:** Proposed user-generic operating standards. This file is the stable entry point used by the tested Codex and Copilot user-level adapters.

**At the start of a new session, open this index and read the eleven canonical theme files below once unless their full, current contents are already reliably available in that session.** For subsequent tasks in the same session, reuse unchanged, verified contents and revisit only relevant or changed themes. A pointer alone is not the contents: explicitly open files when needed and do not claim they were read unless they were. Links are navigation, not automatic imports. Keep project-specific instructions, real provider precedence, stricter task limits and organisation/security policies in effect.

- [Personal development standards](development.md)
- [Preferred agent behaviour](agent-behaviour.md)
- [Standing Git permissions](git-permissions.md)
- [Security defaults](security.md)
- [Reporting conventions](reporting.md)
- [Prompt provision conventions](prompting.md)
- [Content governance](content-governance.md)
- [Process governance](process-governance.md)
- [Architecture and technical decision-making](architecture.md)
- [Cost and resource efficiency](cost-efficiency.md)
- [Knowledge and evidence](knowledge-evidence.md)

**Always-on operator-script rule:** Before giving the owner commands to run a downloaded or ZIP-extracted `.ps1`, apply the [downloaded-script delivery gate](development.md#downloaded-powershell-scripts-and-execution-policy) even when the current task is recovery, archival, deployment, validation or a website workflow. The delivery gate requires a trust and checksum check, confirmed Windows PowerShell host/policy, process-scoped invocation, immediate exit-code handling and separate preview/apply authority. Repository and provider links do not automatically load this requirement; explicitly consult it when the task matches.

**Always-on session rule:** [Reporting](reporting.md#required-completion-report-every-prompt) requires all six completion items at **every prompt**, including an explicit recommendation to reuse the current session, recommend a new master-managed child, or finish without a further session. [Prompting](prompting.md#master-managed-session-transfers) and the [handoff skill](../skills/handoff/SKILL.md) distinguish owner-requested master-to-child handovers, owner-requested child-to-master handbacks and ordinary repository `HANDOFF.md` checkpoints. No child-to-child chaining or unrequested session-transfer document is permitted.

The themes describe the **owner's personal standards across unrelated projects**, not domain, client, product or framework instructions. Similar or duplicated project skills do not qualify for inclusion. Project-specific requirements and skills remain with their owning repositories. Claude Desktop integration is deferred.
