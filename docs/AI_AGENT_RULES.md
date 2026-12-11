# ONE AI — Mandatory AI Agent Rules

These instructions apply to ChatGPT, coding agents, autonomous agents, contractors and human contributors.

## Before doing anything

1. Confirm repository `p1prince/one-ai`, current branch, exact HEAD SHA and target base.
2. Read `docs/PROJECT_PROTECTION_POLICY.md`, this file, `docs/PROJECT_CONTINUATION_RULES.md`, `DEVELOPMENT_PLAN.md` and `DEVELOPMENT_TRACKER.md`.
3. Inspect the actual files and recent commits relevant to the task.
4. Confirm the exact next task from the current tracker and owner instruction.
5. Report the planned scope and any deletion, replacement, migration, signing, release or merge implications before acting.

## Never do without specific prior owner approval

- Delete, replace, truncate, disable, or substantially reduce existing app source, features, modules, tests, SDK, reference plugins, samples, documentation or workflows.
- Replace the real application with a skeleton, stub, demo or simplified substitute.
- Perform broad refactors unrelated to the approved task.
- Force-push, rewrite history, delete branches, merge to `main`, create release tags or publish releases.
- Build an APK, generate/replace signing keys, alter/delete signing secrets, or run a signed release workflow.
- Weaken tests, integrity checks, signing verification, Android security or CI to make a check pass.
- Apply the `owner-approved-destructive-change` label.

A generic instruction such as "continue", "fix the build", "clean up", or "make it work" does not authorize destructive changes.

## Safe implementation procedure

- Use a dedicated task branch created from the verified intended base.
- Keep changes minimal and task-specific.
- Prefer additive changes; preserve compatibility and existing architecture.
- Before committing, inspect the complete diff and status. Explain every deletion and unexpected file change.
- Run relevant tests and integrity checks. Do not claim tests or device checks that were not run.
- Confirm the exact commit SHA and associated CI result after pushing.
- Update the tracker with verified facts only.

## Stop conditions

Stop and ask the owner if:
- The branch/HEAD differs from the expected base.
- The tracker conflicts with the repository.
- A requested fix appears to require deleting or replacing existing code.
- A migration removes files or changes package identity, signing identity, persistent data or plugin contracts.
- A workflow requests secrets or performs a release action outside its approved scope.
- Integrity checks fail or a large/unexpected diff appears.

## Handoff format

Every handoff must state:
- Repository, branch and exact HEAD SHA.
- Task completed and exact changed paths.
- Deletions and why they were necessary (normally none).
- Tests and CI workflow run IDs tied to that SHA.
- What was not tested.
- Whether any owner-only GitHub setting or approval remains.
- One precise next action.

## GitHub owner settings — configure manually

In GitHub repository **Settings → Rules → Rulesets** (or **Settings → Branches** where rulesets are unavailable), create rules covering `main` and `recovery/v1.0-full-source-restoration`:

- Require a pull request before merging.
- Require the `Source Integrity Guard / inspect` status check after it appears on a pull request.
- Require all conversations to be resolved.
- Block force pushes.
- Restrict branch deletion.
- Restrict bypass to the owner only, and avoid broad app/bot bypass.
- Do not require one approving review if the owner is the sole maintainer and cannot approve their own PR. If a trusted independent reviewer is later available, require their review.
- Protect workflow files and repository rules from casual modification.
- Keep administrators' emergency bypass deliberate and auditable.

After saving, reopen each ruleset and verify both target branches are included, enforcement is **Active**, and the required check name matches the actual workflow job. GitHub may require a check to have run once before it can be selected.

These settings are separate from files committed to the repository. A policy document or workflow cannot by itself turn on GitHub branch protection.
