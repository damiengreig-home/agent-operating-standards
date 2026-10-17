# GitHub Copilot integration

**Status:** Capability documented; practical loading in the owner's chosen client not yet demonstrated.

GitHub supports repository-wide `.github/copilot-instructions.md` and agent-oriented `AGENTS.md`. Personal instructions on GitHub.com apply to Copilot Chat **on GitHub.com**, not automatically to every IDE or desktop client. IDE support and global instructions depend on the product.

Pilot in the actual selected Copilot surface. Prefer native user-level configuration where available. When not available, use a thin repository adapter pointing to or embedding the small common rules, and explicitly test actual loading. Do not assume Markdown links import content.

References:
- https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-personal-instructions
- https://docs.github.com/en/copilot/how-tos/configure-custom-instructions-in-your-ide/add-repository-instructions-in-your-ide
