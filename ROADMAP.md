# agent-operating-standards — Roadmap

**Status:** Foundation and substantive standards consolidation merged; universal handoff capability proposed in feature branch; consuming-repository pilot not yet performed.

| Stage | Status | Outcome / acceptance |
| --- | --- | --- |
| Source Markdown inventory | Completed (paths) | 713 Markdown paths inventoried across six repositories; not an exhaustive body-by-body review |
| Targeted classification | Completed | Separate personal operating preferences from project-specific contracts and skills |
| Foundation design and integration | Merged to `main` via PR #1 | Eleven themes and stable entry point; Codex/Copilot reference traversal demonstrated |
| Personal Standards Consolidation | Merged via PR #2 | Substantive and actionable guidance in all eleven themes; source-boundary review and minimal duplication |
| Enriched-content validation | Complete for read-only scenarios and final wording recheck | Codex and Copilot scenario checks passed; three wording clarifications subsequently verified in Codex |
| Wider adoption | Conditional | Adjust repositories only for demonstrated missing instruction coverage; no compulsory six-repo migration |
| Claude Desktop integration | Deferred | No current product access requirement |
| Maintenance | Ongoing | One canonical definition per rule, concise evidence-led updates, no custom infrastructure |
| Universal handoff and reporting templates | Feature-branch implementation, review pending | Distinct core reporting template; source-controlled HANDOFF checkpoint via reusable skill and template; initialisation from verified repository state and canonical five-file root co-location |
| Cross-provider handoff pilot | Not started | Verify Codex and Copilot discovery, first-time HANDOFF initialisation from current project records, safe renames/link repair, checkpoint update and restart/resumption in one consuming repo without changing production |

## Sequence

1. Enrich the eleven theme files with instructions specifying context, desired behaviour, and meaningful escalation limits.
2. Assess consistency, links and overlap without transplanting project policies or specialist skills.
3. Owner approved initial content; Codex and Copilot completed scenario checks and surfaced narrow wording issues.
4. PR #2 was merged following owner review; the Windows PowerShell guidance was later merged via [PR #7](https://github.com/damiengreig-home/agent-operating-standards/pull/7). Preserve `core/operating-principles.md` as the tested entry point.
5. Review the scoped universal handoff and reporting-template PR; owner controls merge. Then verify skill discovery, session-start reconciliation, checkpoint persistence and independent resumption with Codex and Copilot in one representative consuming repository. Adopt in other projects only through separately scoped root co-location and existing-document migrations, not a blanket rename or unrelated refactor.

Historical foundation acceptance is separate from the new handoff pilot. Skill discovery and cross-session continuity have **not** yet been validated by implementation in consuming repositories. Publication, protected merges and source-repository modifications require their own authority.
