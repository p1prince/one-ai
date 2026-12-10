# Security Upgrade Status — 2026-12-10

## Scope and safety boundary

This upgrade is being developed on `security/v1.0-project-protection`, created from the verified recovery HEAD `18c2a4babf26052b736064d7901fb591443e81e4`.

No changes are being made to `main` or the recovery branch. No APK is being built. No signing keys or secrets are being created, changed, read or exposed. No merge, tag or release is authorized.

## Live audit findings

- Repository: `p1prince/one-ai`; default branch: `main`.
- Repository connection reports admin, maintain and push permissions for the connected account.
- At audit time, `main` HEAD was `46e3f5656d476564e364c49b89867dde6359ea9c`.
- Recovered source branch HEAD was `18c2a4babf26052b736064d7901fb591443e81e4`.
- GitHub branch metadata reported `protected: false` for both `main` and the recovery branch.
- Direct branch-protection API read returned HTTP 403 (integration lacks access to this administrative endpoint). The metadata's `protected: false` is the available signal; no rules are claimed active.
- Existing workflows include manual APK build and guarded release workflows. The recovery validation workflow is APK-free.
- The security branch is isolated from both `main` and the recovered branch.

## Added controls in this upgrade

- `docs/PROJECT_PROTECTION_POLICY.md`: non-negotiable project protection, approvals, recovery and release boundaries.
- `docs/AI_AGENT_RULES.md`: mandatory instructions and owner-side GitHub settings checklist.
- `scripts/guard_source_integrity.py`: fail-closed protected-path, source-inventory and line-reduction detector.
- `.github/workflows/source-integrity-guard.yml`: read-only pull-request check named `Source Integrity Guard / inspect`.

The integrity workflow does not build APKs or access secrets. Deletion/reduction exceptions require the owner to apply the dedicated label after reviewing the exact diff. A green check is not permission to merge.

## Owner-only completion still required

The connected GitHub interface can read repository/branch metadata but does not provide a branch-protection write action, and the direct branch-protection endpoint is denied. Therefore an owner must configure and verify the ruleset in GitHub Settings. The workflow must first run on a pull request so its check name can be selected as required.

Recommended targets: `main` and `recovery/v1.0-full-source-restoration`. Require PRs, the source-integrity status check, resolved conversations, no force pushes, no branch deletion, and restrict bypass.

## Validation status

Pending: run the source-integrity workflow against a draft pull request to the recovery branch, inspect its exact result, and verify it reports no unexpected deletions. No APK build is part of this validation.
