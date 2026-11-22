# Frontmatter for agent skills and scoped instructions

**Authority:** User-generic authoring standard for **new or materially edited, project-owned** agent skills and provider-specific instruction files. Follow each consuming provider's current format and any stricter project contract; metadata is not an authorisation or runtime enforcement boundary. Do not rewrite historical documents or vendor-maintained skills solely to add metadata.

## Choose by discovery mechanism

| File type | AOS frontmatter requirement | Activation and limits |
| --- | --- | --- |
| `**/SKILL.md` | **Required YAML** with `name` and `description` following the [Agent Skills specification](https://agentskills.io/specification) | Metadata assists selection. It does not guarantee native discovery, invocation or compliance. |
| `.github/instructions/**/*.instructions.md` intended for **GitHub Copilot automatic path matching** | **Required YAML** with a non-empty string `applyTo` glob; `name` and `description` optional | GitHub.com path-scoped Copilot instructions use `applyTo`; VS Code can also select files by description. Support and inclusion vary by host. |
| `.github/copilot-instructions.md`, `AGENTS.md`, `CLAUDE.md` | **Not required** | Repository-wide instructions use their existing provider discovery; do not introduce YAML as a universal prerequisite. |
| AOS `core/*.md`, general guidance, design, roadmap, decision, change-history and handoff records | **Not required** | These are ordinary Markdown or linked procedural sources, not discoverable `SKILL.md` files. |

A provider-specific **manually attached** `*.instructions.md` file without `applyTo` may be valid in an editor, but is not equivalent to automatically matched GitHub.com repository guidance. Use the appropriate provider-supported location and document manual-only behaviour explicitly; the AOS repository's `.github/instructions/` directory is reserved for automatically matched Copilot instructions. Do not impose the same `applyTo` convention on Codex `AGENTS.md` or Claude rule files that use different routing mechanisms.

## Skill metadata contract

Use YAML frontmatter at the beginning of each project-owned `SKILL.md`. The required `name` is a lowercase hyphenated slug of 1–64 characters, with no leading, trailing or repeated hyphen, and must match the containing directory. The required `description` is a non-empty string of at most 1,024 characters that describes **what the skill does and when it applies**. Specific activation keywords are more useful than a workflow summary.

```yaml
---
name: scope-first-review
description: Use when reviewing consequential changes across affected callers, interfaces and failure paths.
---
```

The specification also permits optional `license`, `compatibility` (at most 500 characters), `metadata` (a string-to-string mapping), and experimental `allowed-tools`. Include an optional field only when a real consuming tool needs it. **Never interpret `allowed-tools` or any other frontmatter as permission to bypass owner Git, disclosure, delegation, execution or deployment authority.** Unknown metadata is not a new governance grant.

## Path-scoped Copilot instructions

For automatically matched instructions in `.github/instructions/`, use a provider-recognised `applyTo` glob for the **files being worked on**, not for the instruction file itself. Keep it narrowly targeted and verify the pattern against actual intended paths; do not use a catch-all merely to force loading.

```yaml
---
name: Python test guidance
description: Use when authoring or reviewing Python tests.
applyTo: 'tests/**/*.py'
---
```

The `name` and `description` fields are optional for GitHub Copilot path-based matching, unlike the Agent Skills requirements. GitHub.com requires `applyTo` for path-scoped files; VS Code may offer additional manual or description-based discovery. Consult the [GitHub Copilot repository-instructions documentation](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) and [VS Code instruction reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference) for the exact installed client. Do not assume an editor feature is available on GitHub.com or another provider.

## Validation and evidence

1. **Source contract:** Validate YAML with a safe parser, reject duplicate mapping keys, enforce required names/descriptions, type/length constraints and non-empty `applyTo` where automatic Copilot path matching is intended. Validate Markdown body, links and source controls separately. Preserve existing file-type exceptions.
2. **Relevant cases:** Exercise valid scalar and folded YAML descriptions, supported optional metadata, malformed YAML, duplicate keys, wrong skill directory/name, overlength or wrongly typed values, unsafe/missing `applyTo`, and harmless frontmatter-free project documents. A valid metadata parser does not establish provider activation.
3. **Provider acceptance:** In a permitted, representative consuming environment, separately observe file discovery, inclusion on a matching task/file and application of the instruction; check a non-matching path and a skill with an irrelevant trigger. Record client version, exact revision and evidence limitations. Do not call source validation behavioural compliance.
4. **Rollout:** For AOS, the existing [validator](../scripts/validate.py) checks tracked skill files and automatically matched `.github/instructions/` files. Its parser uses the pinned [validation dependency](../requirements-validation.txt), installed by existing [Windows CI](../.github/workflows/validate.yml); its static-only option remains partial. **No downstream bulk migration, external plugin setup or provider configuration** is authorised by this source rule. Adopt downstream only in separately authorised scopes.

Keep this policy at one source. Link from the canonical development trigger rather than repeating the rules in provider entry points.

## Vendored third-party metadata boundary (AOS-GOV-025)

The AOS authoring conventions above apply to **project-owned** skills. For a selected upstream softaworks snapshot, the [imported skill validator](../docs/SOFTAWORKS-SKILLS-SYNC.md#imported-snapshot-validation-and-review-gates) safely parses YAML, checks the required matching `name` and bounded `description`, and retains upstream optional fields verbatim. Provider-specific `allowed-tools` lists do not grant Git, execution, disclosure or delegation authority. They are not a reason to rewrite vendor content or relax AOS-owned metadata requirements.

## AOS-GOV-026 | Valid metadata and table syntax

For **AOS-owned** `SKILL.md` files, experimental `allowed-tools` may be represented either as a non-empty bounded string or a bounded YAML sequence of non-empty text entries. The structural validator allows up to 64 entries, each at most 128 characters and at most 4,096 characters in aggregate. It does **not** translate metadata into runtime execution authority, nor establish that every consuming provider accepts both encodings. The upstream version is retained verbatim under the independent vendor source rules.

AOS's pipe-led Markdown table checker now accepts GitHub-Flavoured Markdown delimiter cells containing **one or more hyphens**, optionally with alignment colons. Table header/delimiter structure, column consistency under the AOS authored-source convention, fenced code and local links are still checked. This narrow correction does not claim the checker fully implements the entire GFM grammar or verifies actual renderer output.
