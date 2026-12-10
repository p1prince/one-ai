# ONE AI — Release Tracker

> Active roadmap: `DEVELOPMENT_PLAN.md`  
> Product rules: `docs/PROJECT_CONTINUATION_RULES.md` and `docs/DECISIONS.md`  
> Historical development record: `docs/archive/DEVELOPMENT_TRACKER_PRE_RELEASE.md`

## Current baseline

- Repository: `p1prince/one-ai`
- Development branch: `foundation/bubble-panel-gestures`
- Owner-tested app baseline: `658fd987089ed9770a38fc9545c54362882573ff`
- Current release preparation branch HEAD: `183553aa8337f1fef3d88e7dbf3d81a6475341f8`
- Core application ID: `com.oneai.app`
- Capabilities application ID: `com.oneai.app.capabilities`
- Current version: `0.2.0`, version code `2`
- Proposed first official Core version: `1.0.0`, version code `3`; not applied yet.

## Release status

| Batch | Work | Status | Next action |
|---:|---|---|---|
| 1 | Release baseline and identity audit | Complete | No further audit work unless new evidence changes the baseline. |
| 2 | Permanent release signing and build pipeline | In progress | Run the new manual no-APK validation workflow; establish durable encrypted-key storage before the current artifact expires; later run a signed candidate only after explicit owner authorization. |
| 3 | Core in-app update manager | Not started | Implement after signing pipeline is verified. |
| 4 | Upgrade continuity and data preservation | Not started | Test same package and same release signer, including the one-time debug-to-release transition. |
| 5 | V1.0 release candidate review and owner acceptance | Not started | Requires signed artifact and owner device test. |
| 6 | Merge, tag and publish ONE AI 1.0.0 | Owner authorization required | No merge, tag, publication or release APK without explicit approval. |

## Batch 2 — Permanent signing and build pipeline

### Key generation evidence

- Owner created the four repository Actions secrets: `ONEAI_RELEASE_KEYSTORE_PASSWORD`, `ONEAI_RELEASE_KEY_ALIAS`, `ONEAI_RELEASE_KEY_PASSWORD`, and `ONEAI_RELEASE_BACKUP_PASSPHRASE`.
- The one-time workflow ran on `main`, run ID `48553117745`, attempt 3, exact workflow commit `a7b345256ce46c78baa88f5a32b1f23eb043aefb`.
- Run completed successfully. The steps validating secrets, generating/encrypting the permanent key, and uploading the encrypted backup all passed.
- Artifact: `one-ai-release-keystore-encrypted-backup`, artifact ID `16409937575`, created 10 December 2026, expires 10 March 2027.
- Owner reports downloading the encrypted backup.
- Never regenerate the key. Keep the encrypted backup and its backup passphrase separate.

### Signing integration prepared

- `app/build.gradle.kts` now has a dedicated `oneAiRelease` signing configuration sourced only from environment variables. Debug signing remains unchanged.
- Added `.github/workflows/build-signed-release-candidate.yml`, manual-only and restricted to this development branch. It requires an exact confirmation phrase, restores/decrypts the existing backup on the temporary runner, checks the keystore alias and certificate, builds only Core Release, verifies the APK signing certificate, produces a SHA-256 checksum, uploads a 30-day candidate artifact, and cleans up temporary key material.
- The signed-candidate workflow has not been run. No APK has been built.
- Added `.github/workflows/validate-release-signing-config.yml`, manual-only and development-branch-only. It runs both flavors' JVM tests and lint plus Core Android-test Kotlin compilation, then checks that no APK was produced. It has not yet been run.
- The existing encrypted backup artifact is retained for 90 days and is the workflow's current retrieval source. This is temporary. Durable storage is not yet implemented. The downloaded ZIP is not attached to the conversation, and the GitHub connector cannot create repository Actions secrets or download binary artifact contents; choose a durable owner-controlled method and obtain the encrypted file before changing the workflow. Complete before 10 March 2027.
- Current app version values remain unchanged: `0.2.0` / code `2`. Proposed `1.0.0` / code `3` is deferred to release-candidate review.
- No secrets were changed by this integration. No app code merged into `main`. No public release created.

## Batch 1 audit findings

- Android Validation run #694 (ID `42635137634`) passed on audit HEAD `5b1b6c34ca391deaedce12032108a0c369631722`.
- Validation covers unit tests, lint and Android test-source compilation; it does not build an APK or prove physical-device behavior.
- The manual Android Build workflow builds the Core debug APK and separate Echo sample plugin APK. It is not a release pipeline.
- No permanent signing configuration existed in the app before Batch 2.
- The app uses SharedPreferences-backed storage for provider profiles, active provider, saved commands, plugin metadata/configuration, activity log, Bubble settings and related preferences.
- Provider credentials and ChatGPT session data are encrypted using Android Keystore-backed keys. Reinstalling can require re-entering provider credentials and reconnecting ChatGPT.
- Chat history is in-memory and not persisted.
- The manifest uses `android:allowBackup="false"`; keep this until a security-reviewed backup design exists.
- Plugin APKs are separate Android packages. ONE AI's plugin metadata/trust records are local to ONE AI.
- No complete user-facing whole-app backup/restore feature was found in the audit.

## Safety rules

- Keep Core application ID `com.oneai.app`.
- Never regenerate or expose the permanent signing key.
- Never commit passwords or a decrypted keystore.
- Do not run the signed-candidate workflow, build an APK, merge to `main`, tag, or publish without the owner's explicit authorization.
- Future official updates must use the same package ID and permanent signing identity, with a higher version code.
- Android installation confirmation remains user-controlled; no silent installation.

## Work log

| Date | Reference | Work | Verification |
|---|---|---|---|
| 2026-11-09 | `658fd987089ed9770a38fc9545c54362882573ff` | Owner-tested app baseline | Android Validation #693 passed; owner reports device test passed. |
| 2026-11-09 | `5b1b6c34ca391deaedce12032108a0c369631722` | Release roadmap and archive established | Android Validation #694 passed. |
| 2026-12-10 | `6365ae92509da1f145c304c9eb6538fa033f2adf` | Guarded key-generation workflow and setup instructions prepared | Android Validation #701 passed; no key existed at that point. |
| 2026-12-10 | `a7b345256ce46c78baa88f5a32b1f23eb043aefb` | Added one-time key-generation workflow to `main` only | Generation run #48553117745 attempt 3 succeeded; encrypted artifact created. |
| 2026-12-10 | `c2ad02571741285b0f460e501572404ec2abcb3c`, `b5d68a38d498b796c98570a03444d219f9945184`, `977fc807e7b171926781508e34cb9ad8b7227f4e` | Added Gradle release signing configuration and guarded signed-candidate workflow | No APK built; signed-candidate workflow not run. |
| 2026-12-10 | `170db6f0ae4eadc9f555392a014a927bac40f7f6` | Added manual no-APK release-configuration validation workflow | Await owner-triggered run; no APK is built by this workflow. |

Update this tracker after each batch with exact commit SHA, CI run ID, owner approvals and the next single task.
