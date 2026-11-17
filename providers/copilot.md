# GitHub Copilot integration

**Status:** Capability documented; practical loading in the owner's chosen client not yet demonstrated.

GitHub supports repository-wide `.github/copilot-instructions.md` and agent-oriented `AGENTS.md`. Personal instructions on GitHub.com apply to Copilot Chat **on GitHub.com**, not automatically to every IDE or desktop client. IDE support and global instructions depend on the product.

Pilot in the actual selected Copilot surface. Prefer native user-level configuration where available. When not available, use a thin repository adapter pointing to or embedding the small common rules, and explicitly test actual loading. Do not assume Markdown links import content.

References:
- https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-personal-instructions
- https://docs.github.com/en/copilot/how-tos/configure-custom-instructions-in-your-ide/add-repository-instructions-in-your-ide

**Selective-loading verification for a fresh Copilot client (not established by this repository edit):** In the actual selected GitHub.com/IDE/Desktop surface, establish how the shared entry point is supplied, then observe retrieval of all six mandatory themes. Check that a small documentation task loads no unnecessary specialist theme, while a downloaded PowerShell command request loads `core/development.md` and preserves the execution gate; confirm project-local constraints and the six-part completion/session disposition. Capture client/surface, configured loading mechanism, observed file reads and limitations. A repository link or previous explicit eleven-theme traversal is not evidence of automatic injection.
