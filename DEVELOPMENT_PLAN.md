# ONE AI — V1.0 Release Development Plan

**Purpose:** This is the active execution roadmap for the ONE AI V1.0 release phase. It translates the owner-approved release direction into six controlled batches. It does not replace the product architecture or the original 12-stage Open-Shell Development Plan.

## Authority and relationship to the product plan

- The **ONE AI Official Open-Shell Development Plan** (revised 3 November 2026) remains the source for the product vision, Core-versus-plugin boundary, Floating Bubble requirements, and fixed 12-stage development structure.
- The owner-approved **docs/PROJECT_CONTINUATION_RULES.md** remains mandatory for scope and engineering procedure.
- **DEVELOPMENT_TRACKER.md** records implementation status and evidence. Update it only with verified branch, commit, workflow and test information.
- This file governs the current V1.0 release work. Do not reinterpret it as permission to skip product acceptance requirements or perform a protected release action.

## V1.0 release objective

Prepare a stable, installable ONE AI 1.0.0 release with a permanent signing identity, a guarded signed-build pipeline, an in-app update path, and verified upgrade continuity. The initial distribution channel is GitHub Releases.

The release must preserve the existing package identity:

- Application ID: `com.oneai.app`
- Current recorded app version before the V1.0 version bump: `0.2.0`
- Current recorded versionCode before the V1.0 version bump: `2`
- Proposed V1.0 release version: `1.0.0`
- Proposed V1.0 versionCode: `3`

The proposed version bump is not applied until the release-candidate batch is ready and the change is reviewed.

## Six-batch release roadmap

### Batch 1 — Release baseline and identity audit

**Status: Complete (as recorded in the release tracker).**

Audit and record:
- Repository, active branch, exact HEAD and CI state.
- Application ID/package identity and all version configuration.
- Existing build variants and release build configuration.
- Signing configuration, build workflows and release-related documentation.
- Data/storage behaviour and constraints that affect updates.

**Exit criteria:** A documented baseline with verified package/version identity, known signing/build gaps, and no unapproved APK or release activity.

### Batch 2 — Permanent release signing and build pipeline

**Status: In progress.**

Establish and protect one permanent release signing identity:
- Generate the release keystore once through the guarded owner-authorized workflow.
- Keep the encrypted keystore backup and its backup passphrase separate.
- Store required values only in GitHub Actions secrets; never put secret values in source control, logs, chat, or artifacts.
- Restore/decrypt signing material only on a temporary GitHub Actions runner.
- Verify the expected alias, password, public certificate and signing identity before any signed build.
- Configure the Core release variant to use the permanent signing configuration while leaving debug signing unchanged.
- Keep signed candidate builds manual-only, branch-restricted and protected by an explicit confirmation phrase.
- Verify the resulting APK signature and SHA-256 checksum, upload only the intended candidate artifact, and clean temporary key material.

**Important boundary:** The signing-configuration validation workflow must not produce an APK. The signed-release-candidate workflow is a separate, guarded action. Do not run it or build a signed APK until the owner explicitly authorizes that build.

**Exit criteria:** The permanent signing identity is safely backed up, the signing configuration is validated without building an APK, and the guarded signed-candidate workflow is reviewed and ready for an explicitly authorized run.

### Batch 3 — Core in-app update manager

Implement a safe update path for the Core application:
- Retrieve release metadata over HTTPS from the approved release source.
- Compare installed package identity and version information with the available release.
- Validate the downloaded package against expected metadata, including package identity, version, file size/checksum and release signing identity where supported by the implementation.
- Download with clear progress, failure handling and retry-safe behaviour.
- Hand installation to Android's user-confirmed package installer. Do not attempt silent installation.
- Handle no-update, unsupported-update, network failure, invalid package and installation-cancelled states clearly.

**Exit criteria:** The app can discover, validate and download a compatible update and hand it to Android for user-confirmed installation without bypassing Android security.

### Batch 4 — Upgrade continuity and data preservation

Verify that installing a newer version over an existing installation preserves the intended user state:
- Keep the application ID unchanged.
- Keep the same permanent signing certificate for every release update.
- Increase versionCode for each update.
- Review persisted settings, provider profiles, encrypted credentials, plugin records and other local state for migration compatibility.
- Explicitly document state that is not persisted and therefore cannot be restored by an app update.
- Test the first transition from an existing debug-signed installation to the permanent release-signed installation separately; Android may reject an in-place update when the signing certificates differ.
- Do not weaken backup/security settings or introduce backup/restore functionality without a separately reviewed design.

Known baseline constraints to account for:
- SharedPreferences-backed stores are used; no Room/SQLite/DataStore database was identified in the recorded audit.
- Provider credentials and ChatGPT session material use Android Keystore-backed encryption.
- Chat history is in-memory and is not persisted.
- `android:allowBackup=false` is part of the recorded security posture.
- No complete user-facing backup/restore feature was identified in the recorded audit.

**Exit criteria:** Upgrade behaviour and migration limits are documented and verified for the supported installation paths, with no unintended loss of persisted state.

### Batch 5 — V1.0 release candidate review and owner acceptance

Prepare the release candidate for owner review:
- Review architecture, security, package identity, versioning and permanent signing.
- Review the updater and upgrade-continuity results.
- Run the agreed regression and release-validation checks against exact commit SHAs.
- Review release notes, known limitations and installation/update instructions.
- Produce a signed release candidate only after explicit owner authorization.
- Provide the owner with the candidate artifact and verification information for acceptance.

**Exit criteria:** The owner has reviewed the candidate and explicitly accepted the V1.0 release. A green CI run alone is not owner acceptance.

### Batch 6 — Merge, tag and publish ONE AI 1.0.0

This is the final protected release batch.

Only after explicit owner authorization:
- Merge the approved release changes into `main`.
- Create the `v1.0.0` release tag at the approved commit.
- Publish the approved signed APK and release notes through GitHub Releases.
- Verify the published artifact, checksum, signer and release metadata.
- Confirm the in-app update path can discover the published release.

**Exit criteria:** ONE AI 1.0.0 is published from the owner-approved commit, and the published package has the expected identity, version and permanent signing certificate.

## Global safeguards

1. Preserve the package ID `com.oneai.app`; changing it would create a different Android application identity.
2. Never regenerate or replace the permanent release keystore as a routine fix. If signing material is unavailable or verification fails, stop and report the problem.
3. Never request, display, log or commit secret values, passwords, keystore contents or backup passphrases.
4. Do not build an APK, run a signed candidate build, merge, tag or publish unless the owner explicitly authorizes that specific action.
5. Connector write access is not blanket permission. Make only the focused repository changes approved for the current batch.
6. Do not weaken tests, signing checks, package verification or Android installation security to obtain a green result.
7. Verify exact branch HEADs and exact workflow run/commit associations. Distinguish configuration validation from a signed build, and CI from emulator/device testing.
8. Do not repeat completed work without a concrete discrepancy or missing evidence.
9. Keep the original Open-Shell 12-stage product requirements and generic plugin scope intact. No individual capability plugin is required for the V1.0 foundation release.
10. At each handoff, record the exact branch, commit SHA, changed files, tests, workflow run IDs, limitations, owner approvals and single next task in `DEVELOPMENT_TRACKER.md`.

## Current recorded position at plan restoration

This section is a historical handoff snapshot taken from `DEVELOPMENT_TRACKER.md`; it is not live verification. Recheck the repository and workflow history before acting.

- Batch 1 was recorded complete.
- Batch 2 was recorded in progress.
- The permanent encrypted keystore backup had been generated successfully in workflow run `48553117745`, attempt 3, on `main`. Artifact ID: `16409937575`; the owner confirmed downloading it.
- The owner confirmed creating the `ONEAI_RELEASE_KEYSTORE_BACKUP_BASE64` repository secret from the encrypted backup ZIP.
- Release signing configuration and the guarded signed-candidate workflow were added. No signed APK had been built and the signed-candidate workflow had not been run.
- The no-APK signing-configuration validation workflow had been corrected on `main` at `46e3f5656d476564e364c49b89867dde6359ea9c` to permit selecting the development branch. The tracker at restoration time recorded that it had **not yet been rerun against the development branch**.
- The recorded current app version remained `0.2.0`, versionCode `2`; proposed `1.0.0` / code `3` was deferred.
- No app code had been merged into `main`. No public release had been created.
- Batches 3–6 had not started.

**Recovery update (2026-12-10):** The complete owner-tested source tree was restored on the isolated branch `recovery/v1.0-full-source-restoration` from exact commit `658fd987089ed9770a38fc9545c54362882573ff`. The release signing configuration and guarded workflows have been reapplied to that complete tree. The next action is the no-APK validation workflow on the recovery branch. This recovery does not authorize a signed APK, merge, tag or publication.


## Mandatory project protection policy (2026-12-10)

All V1.0 release work is additionally governed by `docs/PROJECT_PROTECTION_POLICY.md` and `docs/AI_AGENT_RULES.md`. These controls are mandatory and do not change the product architecture or authorize source deletion, APK builds, signing-key changes, merges, tags or publication. The source-integrity PR gate is a detector; GitHub rulesets must separately require its status check. See `docs/SECURITY_UPGRADE_STATUS.md` for the implementation branch and owner-only settings still outstanding.
