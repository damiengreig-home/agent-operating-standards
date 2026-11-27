# Windows operator commands

**Load when:** Producing or reviewing owner-executable Windows/PowerShell commands, repository validation blocks, CLI/Python invocation or downloaded script instructions. This expands the [development trigger](../core/development.md#powershell-76-baseline); it does not grant execution authority.

## Windows shell and native CLI execution

Use a verified PowerShell 7.6 or newer PowerShell 7 host. Respect the actual host policy, command semantics and native exit statuses.

<a id="powershell-77-baseline"></a>

### PowerShell 7.6 baseline

- Use the owner's verified **PowerShell 7.6 or newer 7.x** through `pwsh.exe` as the Windows baseline. Target 7.6.0-compatible features and prefer a security-maintained stable patch. Accept an available compatible host (including Codex 7.6.9 and owner 7.7.x); no exact patch match is required. Check the exact executable and `$PSVersionTable` before execution; do not silently fall back to an unverified legacy shell or assume Bash/WSL behaviour.
- Provide **complete, labelled, directly executable** command blocks with a clear working directory, inputs and expected side effects. Do not rely on prior variables or a fragment of a previous block. Never present JavaScript, Python, Bash syntax or JSON as executable PowerShell; save the source to a file or invoke its actual runtime.
- Use PowerShell block syntax: `if (condition) { ... } elseif (condition) { ... } else { ... }`; define functions with `function Name { ... }` and keep variables scoped. PowerShell 7.6 supports modern operators such as `&&`, `||` and `??`; use them only when their error and null-handling semantics fit the task.
- Set the working directory explicitly with `Set-Location -LiteralPath`. Quote paths containing spaces, prefer `-LiteralPath` for filesystem cmdlets, and use the call operator `&` for executable paths. Pass native arguments as separate array elements rather than constructing a command string to evaluate. Check quoting and interpolation at the **PowerShell-to-native-process boundary**, not as if Bash rules applied.
- For cmdlets, use `-ErrorAction Stop` or scoped `$ErrorActionPreference = 'Stop'` when errors must terminate. For native executables, capture and check `$LASTEXITCODE` immediately, even in PowerShell 7.6; do not infer success from `$?` or preference variables alone.

- For dependent operator commands, enclose the entire dependency chain in one `& { ... }` block or a verified script. An earlier exception in separately pasted statements does not reliably prevent later statements from executing. No terminal PASS unless all required steps succeed.

A minimal, read-only PowerShell 7.6 example (requires Git on `PATH`):

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $exe = 'git'
    $cliArgs = @('--version')
    & $exe @cliArgs
    $exitCode = $LASTEXITCODE
    if ($exitCode -ne 0) { throw "Git version check failed (exit $exitCode)." }
    Write-Output 'PASS: Git CLI available.'
}
```

### Owner-executable PowerShell command delivery

For **every owner-facing PowerShell command or validation procedure**, provide **one self-contained, copy-and-pasteable PowerShell 7.6-or-newer `& { ... }` statement**. Start the executable sequence by selecting the task's **verified required working directory** with `Set-Location -LiteralPath`. Do not rely on a previous pasted block, the shell's inherited directory, undefined session variables or an unverified local path. When the exact required directory is unknown, request/label that missing input or supply a deliberately non-operational template that fails before any consequential step; never invent a path.

Apply [owner-execution simplification](../core/process-governance.md#owner-execution-simplification). Populate established repository, branch, revision, interpreter, data location and other known inputs before delivery; resolve and verify machine-discoverable values inside the block or a maintained entry point. Use non-interactive options where supported, deterministic discovery and explicit validated optional overrides. Do not ask the owner to copy a known SHA, re-enter a known path, choose an unambiguous eligible candidate or type an acknowledgement solely for bookkeeping. Apply the [owner question quality gate](../core/process-governance.md#owner-question-quality) to any interaction, including `Read-Host` or a generated script prompt. Resolve genuine material owner decisions before delivery where feasible; use a non-interactive default and validated optional override. Explain the smallest remaining human-only action, alternatives, side effects, expected output and safe failure remediation. Apply [evidence reuse and targeted retries](operator-evidence.md#applicable-evidence-reuse-and-targeted-retries) instead of reinstalling unchanged environments or repeating unaffected validation.

When validation depends on the **current checked-out remote branch**, include branch freshness within **the same block, before the test**. First verify the repository, expected checked-out branch and tracking upstream. Check the complete local working-tree state, including untracked files. If the checkout is clean and the intended update is authorised, use `git pull --ff-only` (which fetches and only fast-forwards the established upstream), checking its immediate native exit status before running the validation. A clean status alone is not permission to switch branches or merge a divergent history. If the branch, remote, checkout, status or authority is uncertain, **stop** and give a bounded reconciliation instruction instead of silently choosing another revision. Never use `reset --hard`, `clean`, forced pulls, unattended rebases, overwrites or stashing as a freshness shortcut. If validating deliberately uncommitted work, a pinned revision or a specific review diff, **do not update the checkout**; instead identify and verify the exact revision under test. For non-repository operations, omit Git steps rather than adding irrelevant branch updates.

**Illustrative repository-validation template:** Replace the path and branch with independently verified task-specific values **before** offering the command for execution. This illustrates the *single-block delivery shape*, not a standing authorisation to change a checkout. The test command shown is AOS-specific; other repositories use their own verified validation entry point. Any failure stops the dependent test and prevents a false PASS.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $repository = 'C:\Path\To\Repository'
    $expectedBranch = 'EXPECTED_BRANCH'

    if ($expectedBranch -eq 'EXPECTED_BRANCH' -or -not (Test-Path -LiteralPath $repository -PathType Container)) {
        throw 'Supply the verified repository directory and validation branch.'
    }
    Set-Location -LiteralPath $repository

    $currentBranch = & git branch --show-current
    $branchExit = $LASTEXITCODE
    if ($branchExit -ne 0 -or $currentBranch -cne $expectedBranch) {
        throw 'Checked-out branch differs from the verified validation branch.'
    }

    $workingChanges = @(& git status --porcelain=v1 --untracked-files=normal)
    $statusExit = $LASTEXITCODE
    if ($statusExit -ne 0 -or $workingChanges.Count -gt 0) {
        throw 'Local changes or an unreadable working tree require owner reconciliation; no refresh performed.'
    }

    $upstream = & git rev-parse --abbrev-ref --symbolic-full-name '@{upstream}'
    $upstreamExit = $LASTEXITCODE
    if ($upstreamExit -ne 0 -or $upstream -cne "origin/$expectedBranch") {
        throw 'Tracked remote branch does not match the verified upstream.'
    }
    & git pull --ff-only
    $refreshExit = $LASTEXITCODE
    if ($refreshExit -ne 0) { throw "Safe branch refresh failed (exit $refreshExit)." }

    & python scripts/validate.py
    $validationExit = $LASTEXITCODE
    if ($validationExit -ne 0) { throw "AOS validation failed (exit $validationExit)." }
    Write-Output 'PASS: verified branch refreshed safely and AOS validation completed.'
}
```

This is an illustrative template, not a command to send unchanged to an owner whose inputs are established. The template is intentionally cautious: a non-clean checkout is a **stop**, not permission to erase work. Every actual owner-facing block must replace the placeholders with verified values and omit the refresh entirely when it is unnecessary or unsafe. Preserve the separately mandatory [downloaded-script execution-policy gate](../core/development.md#downloaded-powershell-scripts-and-execution-policy) whenever the block invokes a downloaded or ZIP-extracted `.ps1`.


### Related mandatory gates

- Downloaded or ZIP-extracted scripts: apply the [mandatory trusted-source, checksum, host/policy and process-scoped execution gate](../core/development.md#downloaded-powershell-scripts-and-execution-policy) before any runnable owner instruction. The bound policy probe remains there.
- Multiline Python: apply the [temporary-file, source ownership and immediate exit checks](../core/development.md#multiline-python-from-powershell-76), where the synthetic helper remains.
- AWS CLI: also load [AWS identity preflight](aws-cli-preflight.md#aws-cli-authentication-and-identity-preflight) for any account-scoped command.
- Structured data, byte integrity and subprocesses: retain the relevant [development safeguards](../core/development.md#structured-data-and-subprocess-boundaries).
