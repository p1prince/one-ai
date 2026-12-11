# ONE AI — Permanent Release Signing Setup

## Current state

The permanent signing key has been generated once. The successful GitHub Actions run is [run 48553117745](https://github.com/p1prince/one-ai/actions/runs/48553117745), attempt 3. Its encrypted backup artifact was downloaded by the owner.

The owner has now created the additional repository Actions secret `ONEAI_RELEASE_KEYSTORE_BACKUP_BASE64`, containing a Base64 copy of the encrypted backup ZIP. The signed-candidate workflow has been updated to restore the encrypted ZIP from that protected secret, then decrypt and verify the keystore on the temporary GitHub runner. The original expiring artifact remains available as a separate recovery copy until 10 March 2027.

## Required repository secrets

These secrets must remain unchanged:

- `ONEAI_RELEASE_KEYSTORE_PASSWORD` — at least 20 characters.
- `ONEAI_RELEASE_KEY_ALIAS` — the alias used when the key was created (expected value: `oneai-release`).
- `ONEAI_RELEASE_KEY_PASSWORD` — at least 20 characters.
- `ONEAI_RELEASE_BACKUP_PASSPHRASE` — at least 32 characters; decrypts the encrypted backup.
- `ONEAI_RELEASE_KEYSTORE_BACKUP_BASE64` — Base64 text of the encrypted backup ZIP; this is not a plaintext keystore.

Never paste any secret into chat, source files, workflow inputs, or logs. Do not expose or commit the decrypted JKS file. Keep an independent copy of the encrypted ZIP and the backup passphrase in separate secure locations.

## Signing and build workflow

- `app/build.gradle.kts` defines a dedicated `oneAiRelease` signing configuration. It reads the keystore path and passwords from environment variables. Debug builds continue to use Android's debug signing.
- `.github/workflows/build-signed-release-candidate.yml` is manual-only and restricted to `recovery/v1.0-full-source-restoration`. It requires the exact confirmation phrase `BUILD-ONEAI-SIGNED-RELEASE-CANDIDATE`.
- The workflow reads the encrypted ZIP from `ONEAI_RELEASE_KEYSTORE_BACKUP_BASE64`, checks the ZIP, extracts the encrypted JKS and public certificate, decrypts the JKS only on the temporary runner, checks the keystore alias/password, and compares the recovered certificate with the public certificate from the backup.
- If explicitly authorized and run, it builds only Core Release, verifies that the APK uses the permanent signing certificate, creates a SHA-256 checksum, uploads a 30-day candidate artifact, and removes temporary signing material.
- It does not publish a GitHub Release or merge anything into `main`.

## Validation and limitations

- `.github/workflows/validate-release-signing-config.yml` is a separate manual-only workflow. It runs tests, lint and Android test-source compilation without building an APK.
- Neither workflow has been run after the latest signing-backup integration. No signed APK has been built.
- The encrypted backup secret removes the build workflow's dependency on the March 2027 artifact, but GitHub Actions secrets are not a substitute for an independent owner-controlled backup. Keep the original encrypted ZIP and passphrase safe.
- The current app version remains `0.2.0` / version code `2`. The proposed first official version is `1.0.0` / code `3`, but version changes are deferred until release-candidate review.
- A debug-installed app may not accept an update signed with the new permanent release key. Plan the first debug-to-release transition and protect user data before any uninstall.
- The capabilities flavor has a different application ID and is not the consumer Core release target.

## Recovery

On a trusted computer, decrypt `oneai-release.jks.gpg` with GPG using `ONEAI_RELEASE_BACKUP_PASSPHRASE`. The resulting JKS also requires the keystore password, key password, and alias. The PEM certificate and fingerprint are public verification material. Keep the encrypted backup and its passphrase in separate secure locations.


## Project-protection requirements

Release signing and release workflows are also governed by `docs/PROJECT_PROTECTION_POLICY.md` and `docs/AI_AGENT_RULES.md`. No signing key, backup, password, alias or Actions secret may be regenerated, rotated, deleted or exposed without separate explicit owner authorization. A successful validation workflow is not permission to build an APK, merge, tag or publish.
