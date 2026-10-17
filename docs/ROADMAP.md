# agent-operating-standards — Roadmap

**Status:** Eleven canonical personal themes adopted; modular reference traversal verified in Codex and Copilot Desktop; Claude deferred.

| Stage | Status | Outcome |
| --- | --- | --- |
| Source Markdown inventory | Complete (paths) | 713 paths across six repositories |
| Instruction classification | Targeted review complete; exhaustive semantic review not claimed | Keep generic operating preferences separate from local domain authority |
| Eleven-theme modular core | Implemented on feature branch | One source file per theme; stable compatibility entry point |
| Codex/Copilot initial pilot | Passed for former monolithic reference | User-level pointers and explicit file reading demonstrated |
| Modular-loading regression | Passed — Codex and Copilot | In new read-only sessions, both followed their user-level pointers, explicitly read index plus eleven theme files; no missing files. Not automatic full-text injection |
| Claude Desktop | Deferred | Non-blocking until suitable owner access |
| Wider adoption | Pending | Verify user-level loading in another repo before considering local adapters |
| Maintain | Ongoing | No duplicated standards, custom loaders or framework migration |

## Next action

Run a single short **read-only test in a different existing project** to check whether user-level instructions remain available without adding another project adapter. No need to repeat all eleven reads if the reference and boundaries are established. Continue without Claude; do not change source repositories for a recognition test.
