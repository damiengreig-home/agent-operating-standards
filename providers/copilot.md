# GitHub Copilot integration

**Status:** 18 November 2026 owner-supplied Copilot desktop evidence demonstrates discovered home file-backed pointer, explicit initial entry plus all six mandatory reads and observable reuse. Operational native loading PASS WITH LIMITATIONS; global versus repository-local origin not isolated. See [current reconciliation](../docs/DESIGN.md#aos-ops-014-provider-assurance-reconciliation), including historical reporting failure and subsequent improvement. Technical enforcement unverified.

GitHub supports repository-wide `.github/copilot-instructions.md` and agent-oriented `AGENTS.md`. Personal instructions on GitHub.com apply to Copilot Chat **on GitHub.com**, not automatically to every IDE or desktop client. IDE support and global instructions depend on the product.

Original pilot approach (future material changes only): use the actual selected Copilot surface. Prefer native user-level configuration where available. When not available, use a thin repository adapter pointing to or embedding the small common rules, and explicitly test actual loading. Do not assume Markdown links import content.

References:
- https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-personal-instructions
- https://docs.github.com/en/copilot/how-tos/configure-custom-instructions-in-your-ide/add-repository-instructions-in-your-ide

**Selective-loading verification reference for future material changes:** In the actual selected GitHub.com/IDE/Desktop surface, establish how the shared entry point is supplied, then observe retrieval of all six mandatory themes. Check that a small documentation task loads no unnecessary specialist theme, while a downloaded PowerShell command request loads `core/development.md` and preserves the execution gate; confirm project-local constraints and the six-part completion/session disposition. Capture client/surface, configured loading mechanism, observed file reads and limitations. A repository link or previous explicit eleven-theme traversal is not evidence of automatic injection.

## External skills (AOS-GOV-015)

Apply the [external skill policy and compatibility matrix](../guidance/external-skills.md). The assessed [upstream README](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/README.md) documents a GitHub Copilot **CLI** marketplace installation path. Do not infer equivalent support, hooks, slash commands or subagent capability in Copilot Desktop, IDE or GitHub.com. Establish the exact owner-selected client, actual installed revision/version, skill mechanism and available tools before asserting functionality. No installation, marketplace registration, settings change or delegation is authorised by this reference.

If native skills are unavailable, follow the [offline local-source resolution](../guidance/external-skills.md#skill-source-resolution-including-offline-environments), including the owner's approved Windows checkout when accessible. Do not assume that this client can read host files or the pinned revision, or that manual application supplies native tools. No GitHub connectivity or plugin installation is required for compatible instruction-only application.

Use the [focused conformance scenarios](../guidance/external-skills.md#focused-provider-conformance) on the actual surface. Record unavailable or incompatible native skills honestly and use equivalent AOS practice where appropriate. If automatic bootstrap conflicts with AOS, do not proceed with the conflicting action. No new native acceptance, independent reviewer, configuration change or technical enforcement is claimed by source integration.
