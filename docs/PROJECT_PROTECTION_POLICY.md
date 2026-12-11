# ONE AI Project Protection Policy

**Status:** Owner-authorized security upgrade; implementation branch: `security/v1.0-project-protection`.
**Applies to:** Every branch, contributor, AI agent, automation, build and release process in `p1prince/one-ai`.

## Non-negotiable rule

ONE AI's existing application, architecture, features, tests, plugin SDK, reference plugins, samples, build configuration and documentation are protected project assets. No agent, contributor or workflow may silently delete, replace, shrink, disable, bypass or rewrite them.

No safeguard can promise that loss is mathematically impossible. This policy uses independent controls to prevent unauthorized changes, detect suspicious changes before merge, and preserve recoverable copies.

## Authority and approval

1. The repository owner is the final authority for product scope and destructive changes.
2. An AI agent's tool access, push permission, task assignment, prior approval, or a green build is **not** blanket permission to delete or redesign existing code.
3. Explicit approval must identify the affected paths or scope and the reason. Silence, ambiguity, or a generic "continue" is not destructive-change approval.
4. Any deletion of existing source, tests, modules, SDK, plugins, samples, workflows, signing configuration, or release records requires advance owner approval.
5. For a pull request containing approved destructive changes, the owner must apply the GitHub label `owner-approved-destructive-change` after reviewing the exact diff. The label is an exception record, not permission to merge by itself.
6. No AI may apply that approval label on the owner's behalf.

## Mandatory pre-change procedure

Before every task, an agent must:
- Verify repository, branch, exact HEAD SHA, working-tree state where available, and base branch.
- Read this policy, `docs/AI_AGENT_RULES.md`, `docs/PROJECT_CONTINUATION_RULES.md`, the active development plan and tracker.
- Inspect the relevant source, tests, callers, module boundaries and current CI evidence.
- State the narrow intended change and list any expected deletions or migrations.
- Stop and ask before any unapproved destructive or broad change.
- Never infer missing repository state from old chat summaries or stale tracker entries.

## Protected assets

At minimum, preserve:
- `app/src/main/`, `app/src/test/`, `app/build.gradle.kts`, Gradle settings and root build configuration.
- `one-ai-plugin-sdk/`, `one-ai-plugin-testkit/`, `reference-plugins/`, and `samples/`.
- Existing GitHub Actions workflows, release signing configuration, permanent signing identity references and security checks.
- Development plans, decisions, handoff rules, tracker and recovery records.

Renames or reorganizations must preserve behaviour, tests, history where practical, and documented module boundaries. They must be reviewed as migrations, not disguised as deletions.

## Git and branch handling

- Never force-push, rewrite published history, delete a protected branch, or reset a shared branch.
- Never commit directly to `main`; changes are proposed through pull requests.
- Do not merge, tag, publish, or release without separate explicit owner authorization.
- Keep the recovered source checkpoint and its restoration branch intact.
- Do not use `git add -A` or broad generated-file staging without reviewing the staged diff.
- Every task ends with exact changed paths, commit SHA, CI run IDs, test results and known limitations.

## Automated source-integrity gate

`.github/workflows/source-integrity-guard.yml` runs on pull requests. It checks the proposed diff against its base and fails closed when protected source is deleted, required modules disappear, source inventories shrink unexpectedly, or large source-line reductions occur.

The only exception is an owner-reviewed pull request carrying `owner-approved-destructive-change`. The workflow itself is read-only and does not build APKs, access signing secrets, or modify repository content.

This check is a detector, not a replacement for branch rules. A required status check only blocks merging when the repository's GitHub branch/ruleset configuration actually requires that check.

## Release and secrets

- Existing permanent signing keys, encrypted backup and all GitHub secrets are immutable during ordinary development.
- Never generate a replacement key, rotate/delete secrets, expose secret values, or change signing workflows without explicit owner approval for that exact operation.
- Ordinary CI must not build APKs unless its task explicitly requires and is authorized to do so.
- Signed candidate builds, release tags, publishing and merging remain separately gated owner actions.
- No secret may be printed, copied into source, placed in a PDF, or requested in chat.

## Independent recovery

Maintain at least one immutable known-good source commit and a separate recovery branch. Before a risky migration, record the known-good SHA and verify that it can be checked out. Periodically export a repository archive to owner-controlled storage. A Git branch alone is not an independent backup because it shares the same repository and administrative failure domain.

## Required validation

A green build is necessary but insufficient. For material changes, validate:
- Compilation, JVM tests, lint and relevant Android test-source compilation.
- Protected module and required-file presence.
- Source inventory and deletion/line-reduction report.
- Exact diff review and absence of unrelated changes.
- Signing/package identity where relevant.
- Exact workflow run association with the tested commit.

No emulator/device verification may be claimed unless it was actually performed.

## Incident response

If unexpected deletion, source reduction, signing drift or workflow bypass is detected:
1. Stop further writes, merges, releases and signing operations.
2. Preserve the affected commit and workflow logs; do not force-push or delete evidence.
3. Identify the last verified known-good SHA.
4. Restore on a new isolated recovery branch.
5. Compare restored protected paths against the known-good commit.
6. Run APK-free validation and record exact evidence.
7. Resume only after the owner reviews the incident summary.

## GitHub settings still requiring owner/admin UI confirmation

The GitHub connector available to this session can read branch metadata but does not expose branch-protection write operations; its branch-protection read endpoint is also denied by the current integration. Therefore this upgrade does not claim that server-side branch rules are enabled. The owner must configure and verify:
- Ruleset/branch protection for `main` and the recovery branch.
- Require pull requests and required status check `Source Integrity Guard / inspect`.
- Block force-push and branch deletion.
- Require conversation resolution and restrict bypass where available.
- Restrict who can modify repository rules and GitHub Actions workflows.

Recommended rule settings and verification steps are in `docs/AI_AGENT_RULES.md`. Do not require an independent reviewer if the owner works alone and GitHub would make self-approval impossible; use the required CI checks plus explicit owner-controlled merge instead.
