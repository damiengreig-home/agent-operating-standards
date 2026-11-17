# Codex integration

**Status:** Native behaviour not yet demonstrated for the owner's desktop environment.

Codex supports project instructions through `AGENTS.md` and user-level instruction configuration, but exact file placement, loading context and precedence must be verified for the installed client.

Pilot: configure the smallest native user-level hook for [../core/operating-principles.md](../core/operating-principles.md), then verify that it loads from a different working repository, respects local restrictions and discovers one relevant skill. A relative link in this file does not make this document auto-load.

Do not alter the six existing source repositories to compensate for an unverified mechanism.

**Selective-loading verification for a fresh Codex client (not established by this repository edit):** Confirm that the configured user-level entry point is actually seen, that all six mandatory themes are retrieved, and that a documentation-only task does not require the unrelated specialist themes. Then test a downloaded PowerShell-script instruction scenario to confirm `core/development.md` is consulted **before** providing a runnable command; test a task-specific project security rule and the six-part completion/session recommendation. Record the client/version, observed files, checks and gaps; distinguish explicit manual lookup from native loading. Do not infer completion from historical eleven-theme traversal alone.
