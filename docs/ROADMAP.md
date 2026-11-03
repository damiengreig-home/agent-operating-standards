# agent-operating-standards — Roadmap

**Status:** Universal handoff and reporting capability merged via PR #8; first consuming-repository pilot implemented through PRs #3–#5. Terminal merge-stability rule incorporated; final independent post-PR-#5 verification remains outstanding.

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
| Universal handoff, reporting and co-location | Merged via PR #8 | Root entry documents plus docs planning/decisions/history, context-rich HANDOFF, distinct owner reporting and selective bootstrap |
| Cross-provider handoff pilot | Implemented; final acceptance check pending | dbt-agentic-framework PRs #3–#5 merged; Codex/Copilot read-only resumption and terminal reasoning observed. Merge-stable checkpoint corrected; final fresh-session check on merged PR #5 not yet observed. Automatic native skill discovery remains unverified and is not a required acceptance gate |

## Sequence

1. Enrich the eleven theme files with instructions specifying context, desired behaviour, and meaningful escalation limits.
2. Assess consistency, links and overlap without transplanting project policies or specialist skills.
3. Owner approved initial content; Codex and Copilot completed scenario checks and surfaced narrow wording issues.
4. PR #2 was merged after owner review; PR #7 later added Windows guidance. Preserve `core/operating-principles.md` as the tested entry point.
5. [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8) merged. The separately scoped dbt-agentic-framework pilot merged [PRs #3–#5](https://github.com/damiengreig-home/dbt-agentic-framework/pulls?q=is%3Apr+is%3Amerged), exposing and correcting a terminal-checkpoint self-reference defect. One final read-only resumption check against merged PR #5 remains as acceptance evidence; it should not create an additional administrative handoff PR.

Initial handoff discovery by repository link, safe reconciliation, selective reading and terminal-state reasoning have been observed across Codex and Copilot; automatic skill discovery and same-context provider transfer are not demonstrated. A final independent post-PR-#5 check has not yet been reported. Publication, protected merges and source-repository modifications require their own authority.
