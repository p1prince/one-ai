# ONE AI — Release Tracker

> Active roadmap: `DEVELOPMENT_PLAN.md`  
> Product rules: `docs/PROJECT_CONTINUATION_RULES.md` and `docs/DECISIONS.md`  
> Historical development record: `docs/archive/DEVELOPMENT_TRACKER_PRE_RELEASE.md`

## Current baseline

- Repository: `p1prince/one-ai`
- Development branch: `foundation/bubble-panel-gestures`
- Owner-tested app baseline: `658fd987089ed9770a38fc9545c54362882573ff`
- Current release preparation branch HEAD before this tracker update: `cb0d6742035517520ad6e99ca2b6721b1f663eb8`
- Core application ID: `com.oneai.app`
- Capabilities application ID: `com.oneai.app.capabilities`
- Current version: `0.2.0`, version code `2`
- Proposed first official Core version: `1.0.0`, version code `3`; not applied yet.

## Release status

| Batch | Work | Status | Next action |
|---:|---|---|---|
| 1 | Release baseline and identity audit | Complete | No further audit work unless new evidence changes the baseline. |
| 2 | Permanent release signing and build pipeline | In progress | Run the corrected no-APK validation workflow against the development branch; verify protected encrypted-backup restoration before any signed build. |
| 3 | Core in-app update manager | Not started | Implement after signing pipeline is verified. |
| 4 | Upgrade continuity and data preservation | Not started | Test same package and same release signer, including the one-time debug-to-release transition. |
| 5 | V1.0 release candidate review and owner acceptance | Not started | Requires signed artifact and owner device test. |
| 6 | Merge, tag and publish ONE AI 1.0.0 | Owner authorization required | No merge, tag, publication or release APK without explicit approval. |

## Batch 2 — Permanent signing and build pipeline

### Key generation evidence

- Owner created the original four repository Actions secrets: `ONEAI_RELEASE_KEYSTORE_PASSWORD`, `ONEAI_RELEASE_KEY_ALIAS`, `ONEAI_RELEASE_KEY_PASSWORD`, and `ONEAI_RELEASE_BACKUP_PASSPHRASE`.
- The one-time workflow ran on `main`, run ID `48553117745`, attempt 3, exact workflow commit `a7b345256ce46c78baa88f5a32b1f23eb043aefb`.
- Run completed successfully. The steps validating secrets, generating/encrypting the permanent key, and uploading the encrypted backup all passed.
- Artifact: `one-ai-release-keystore-encrypted-backup`, artifact ID `16409937575`, created 10 December 2026, expires 10 March 2027.
- Owner reports downloading the encrypted backup. Never regenerate the key.

### Signing integration and protected backup

- `app/build.gradle.kts` has a dedicated `oneAiRelease` signing configuration sourced only from environment variables. Debug signing remains unchanged.
- `.github/workflows/build-signed-release-candidate.yml` is manual-only and restricted to this development branch. It requires an exact confirmation phrase, restores the encrypted backup from repository secret `ONEAI_RELEASE_KEYSTORE_BACKUP_BASE64`, decrypts it only on the temporary runner, checks the keystore alias/password and certificate, builds only Core Release, verifies the APK signing certificate, produces a SHA-256 checksum, uploads a 30-day candidate artifact, and cleans up temporary key material.
- Owner confirmed creating `ONEAI_RELEASE_KEYSTORE_BACKUP_BASE64` from the encrypted backup ZIP. Secret values are not visible to the assistant and have not been read.
- The original expiring artifact remains an independent recovery copy. Keep the encrypted ZIP and backup passphrase safe and separate.
- `.github/workflows/validate-release-signing-config.yml` is manual-only and runs tests, lint and Android test-source compilation without producing an APK. Its copy on `main` now permits manual dispatch against either `main` or `foundation/bubble-panel-gestures`; select the development branch so checkout and Gradle tasks use the current app source.
- First validation attempt: run `48563388393` on `main`, commit `3b0eaab0aea3cbdb06be38bddb8a68458592f04c`, failed because the older main branch does not define `:app:testCoreDebugUnitTest`. Setup steps succeeded; this was a branch/task mismatch, not a signing-key validation failure. No APK was produced.
- The corrected workflow has been committed to `main` as `46e3f5656d476564e364c49b89867dde6359ea9c`. It has not yet been rerun against the development branch.
- No app code has been merged into `main`. No public release has been created.
- Current app version values remain unchanged: `0.2.0` / code `2`. Proposed `1.0.0` / code `3` is deferred to release-candidate review.

### Batch 2 work log

| Date | Reference | Work | Verification |
|---|---|---|---|
| 2026-11-09 | `658fd987089ed9770a38fc9545c54362882573ff` | Owner-tested app baseline | Android Validation #693 passed; owner reports device test passed. |
| 2026-11-09 | `5b1b6c34ca391deaedce12032108a0c369631722` | Release roadmap and archive established | Android Validation #694 passed. |
| 2026-12-10 | `6365ae92509da1f145c304c9eb6538fa033f2adf` | Guarded key-generation workflow and setup instructions prepared | Android Validation #701 passed; no key existed at that point. |
| 2026-12-10 | `a7b345256ce46c78baa88f5a32b1f23eb043aefb` | Added one-time key-generation workflow to `main` only | Generation run #48553117745 attempt 3 succeeded; encrypted artifact created. |
| 2026-12-10 | `c2ad02571741285b0f460e501572404ec2abcb3c`, `b5d68a38d498b796c98570a03444d219f9945184`, `977fc807e7b171926781508e34cb9ad8b7227f4e` | Added Gradle release signing configuration and guarded signed-candidate workflow | No APK built; signed-candidate workflow not run. |
| 2026-12-10 | `170db6f0ae4eadc9f555392a014a927bac40f7f6` | Added manual no-APK release-configuration validation workflow | First run on old main failed due unavailable variant task; corrected workflow now allows validation against development branch. |
| 2026-12-10 | `5fb905a7e170fa05e8379cdd667b01d900721882`, `9a0320c219cc05db7066a3b0f159a9e3e2f61cb4` | Updated signed workflow to restore encrypted backup from protected repository secret; documented setup | No APK built; workflows not run. |
| 2026-12-10 | `46e3f5656d476564e364c49b89867dde6359ea9c` | Updated main-branch validation workflow to permit selecting the development branch | Pending owner-triggered no-APK validation run. |

## Safety rules

- Keep Core application ID `com.oneai.app`.
- Never regenerate or expose the permanent signing key.
- Never commit passwords or a decrypted keystore.
- Do not run the signed-candidate workflow, build an APK, merge to `main`, tag, or publish without the owner's explicit authorization.
- Future official updates must use the same package ID and permanent signing identity, with a higher version code.
- Android installation confirmation remains user-controlled; no silent installation.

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

Update this tracker after each batch with exact commit SHA, CI run ID, owner approvals and the next single task.
