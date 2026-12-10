# ONE AI — Release Tracker

> **Active roadmap:** `DEVELOPMENT_PLAN.md`  
> **Mandatory product scope and architecture:** `docs/PROJECT_CONTINUATION_RULES.md` and `docs/DECISIONS.md`  
> **Historical development record:** `docs/archive/DEVELOPMENT_TRACKER_PRE_RELEASE.md`  
> **Historical handoff:** `docs/archive/HANDOFF_PROMPT_PRE_RELEASE.md`

This tracker is the active record for the V1.0 release and distribution phase. It replaces the old stage tracker as the active work queue; it does not erase the prior implementation history.

## Current baseline

- Repository: `p1prince/one-ai`
- Active development branch: `foundation/bubble-panel-gestures`
- Current branch HEAD before the tracker audit update: `5b1b6c34ca391deaedce12032108a0c369631722`
- Owner-tested app baseline: `658fd987089ed9770a38fc9545c54362882573ff`
- The audited HEAD is a documentation-only child of the owner-tested app baseline.
- Android Validation run #694 (ID `42635137634`) passed on exact audited HEAD `5b1b6c34ca391deaedce12032108a0c369631722`.
- Owner reports that the app at the tested baseline works as expected on the phone.
- Core application ID: `com.oneai.app`
- Capabilities flavor application ID: `com.oneai.app.capabilities` (separate flavor identity; not the Core update target)
- Configured version name: `0.2.0`
- Configured Android version code: `2`
- Proposed first official Core release: `1.0.0`, version code `3`, subject to release-build variant verification.

## Release status

| Batch | Work | Status | Evidence / next action |
|---:|---|---|---|
| 1 | Release baseline and identity audit | ✅ Complete | Exact branch HEAD and CI verified; Core and capabilities application IDs and version values inspected; build/validation workflows reviewed; repository release-signing configuration and upgrade/data-continuity risks documented below. |
| 2 | Permanent release signing and build pipeline | 🟡 Preparation only | Owner approved adding a guarded, manual keystore-generation workflow and phone-friendly instructions. No key has been generated; owner must create the four Actions secrets and explicitly run the workflow. Gradle signing and release build pipeline remain unconfigured. |
| 3 | Core in-app update manager | ⚪ Not started | Must be included before first public V1.0 so V1.0 can discover later releases. |
| 4 | Upgrade continuity and data preservation | ⚪ Not started | Test same-package, same-release-signer in-place upgrades and data continuity. |
| 5 | V1.0 release candidate review and owner acceptance | ⚪ Not started | Requires exact signed artifact and device test evidence. |
| 6 | Merge, tag and publish ONE AI 1.0.0 | 🔒 Owner authorization required | No merge, tag, release publication or release APK is authorized yet. |

## Batch 2 — Signing preparation (not yet key generation)\n\n- Added `.github/workflows/prepare-release-keystore.yml`, a manually triggered workflow restricted to `foundation/bubble-panel-gestures` and an exact confirmation phrase. It requires four pre-created Actions secrets, checks for a prior successful generation run, creates a 4096-bit RSA JKS key with a 10,000-day validity, exports the public certificate/fingerprint, and uploads only a GPG AES-256-encrypted keystore backup.\n- Added `docs/RELEASE_SIGNING_SETUP.md` with phone-based secret setup, one-time generation, download, recovery, and safety instructions.\n- No keystore has been generated. No Actions secrets have been created or changed. No APK has been built. No Gradle release-signing configuration has been added.\n- The encrypted artifact has a 90-day retention limit and must be downloaded immediately. A separate durable retrieval path for the future signing workflow must be designed before relying on the artifact as long-term build storage.\n- Next owner action: create the four repository secrets using a password manager, then explicitly authorize/run the one-time workflow. Do not run it until the encrypted backup and recovery details can be retained safely.\n\n## Batch 1 — Audit findings

### Identity and versioning

- Core app ID is `com.oneai.app`; the capabilities flavor has a distinct ID, `com.oneai.app.capabilities`.
- Both flavors currently declare version code `2`; Core version name is `0.2.0` and capabilities version name is `0.2.0-capabilities`.
- The first official Core release should use a version code greater than 2. Code `3` is the current proposal, pending confirmation against the actual release variant configuration in Batch 2.
- Preserve `com.oneai.app` as the Core package ID. Do not change it as part of release preparation.

### CI and build workflows

- Android Validation run #694, ID `42635137634`, completed successfully on exact audited HEAD `5b1b6c34ca391deaedce12032108a0c369631722`.
- Validation runs unit tests, lint and Android test-source compilation. It does not build or package an APK and does not constitute emulator/device runtime verification.
- `.github/workflows/android.yml` is manual-only (`workflow_dispatch`). It builds the Core debug APK and the separate Echo sample plugin APK. It is not a signed release pipeline and does not publish GitHub Releases.
- No GitHub Releases were present at the time of the audit.

### Signing and first-update compatibility

- No permanent release signing configuration or signed-release workflow is established in the tracked repository.
- The audit cannot establish whether a private keystore exists outside the repository or inspect protected GitHub Actions secrets. Do not infer that no external key exists.
- The signing certificate of the APK currently installed on the owner's device has not been measured/recorded.
- A debug-installed app generally cannot be updated in place by a differently signed release APK. Plan and test the initial debug-to-release transition carefully; it may require a one-time uninstall/reinstall.
- Once the official release signer is established, every future update must retain the same application ID and signing identity and use a strictly higher version code.

### Data and credential continuity

- The app uses SharedPreferences-backed storage for provider profiles, active provider selection, saved commands, plugin metadata/configuration, activity history, Bubble state and related settings.
- Provider credentials and the ChatGPT session are encrypted with Android Keystore-backed keys. An exported copy of encrypted preference values alone cannot restore those credentials after the original app/key context is removed; users may need to re-enter API credentials and reconnect ChatGPT after a reinstall.
- Chat history is currently in-memory and is not persisted.
- The manifest sets `android:allowBackup="false"`. Keep that setting until a deliberate, security-reviewed backup design exists; do not silently enable backup of secrets.
- Plugin APKs are separate Android packages. Uninstalling ONE AI does not normally uninstall those packages, but ONE AI's local plugin metadata/trust records may be lost and need to be restored or reconfirmed.
- No complete user-facing whole-app backup/export/restore feature was identified in the audited app UI/source. Plugin import is not equivalent to app-data backup.

## Important constraints

- Do not rebuild completed app features or restart the product roadmap.
- Keep `applicationId = com.oneai.app` for Core.
- Do not reset Android `versionCode`; current configured value is 2. The first official release must use a higher value, confirmed across variants.
- Keep the permanent release keystore private, backed up, and out of Git.
- Do not create/import a key or change GitHub signing secrets without explicit owner authorization.
- Protect user data before any one-time debug-to-release transition.
- Future official updates must use the same package ID and release-signing identity, and a strictly higher version code.
- The updater is Core functionality and must ship in V1.0 if V1.0 is expected to detect future releases.
- Android installation confirmation remains user-controlled. No silent install.
- No merge, release build, release-key operation, or publication without explicit owner authorization.

## Work log

| Date | Commit / reference | Work | Verification |
|---|---|---|---|
| 2026-11-09 | `658fd987089ed9770a38fc9545c54362882573ff` | Owner-tested current app baseline, including Floating Bubble interaction and Settings section navigation | Android Validation #693 passed on exact SHA; owner reports device test passed |
| 2026-11-09 | `5b1b6c34ca391deaedce12032108a0c369631722` | Established the V1.0 release roadmap and archive structure | Android Validation #694 passed on exact SHA; documentation-only commit |
| 2026-12-10 | `7b56a288b9a69e8a5e610cc276310249be37d0f8` | Completed Batch 1 identity, CI/workflow, signing-configuration and data-continuity audit; recorded findings and next batch | Tracker-only documentation commit; no app source, APK, signing key or secret changed |\n| 2026-12-10 | `1391aa82c411e85499f9bb417f71417a5431fb69`, `6d0757d3154746619b742c26e9d760fb8ee8cd35`, `3d7de6d825b16c8686c857d0248659f3e000c8ab`, `d9296fa1218c8bdf411b6a32f884a3d8c078caec` | Prepared guarded one-time encrypted keystore workflow and phone-friendly setup/recovery documentation | Workflow/docs only; no key generated, no secrets changed, no APK built; CI verification pending |

Update this file after each batch with exact commit SHA, CI run ID, device/emulator evidence, owner approvals, and the next single task. Never mark a batch complete based on a plan or a code review alone.
