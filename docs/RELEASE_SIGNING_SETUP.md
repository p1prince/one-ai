# ONE AI — Permanent Release Signing Setup

## Current state

The permanent signing key has been generated once. The successful GitHub Actions run is [run 48553117745](https://github.com/p1prince/one-ai/actions/runs/48553117745), attempt 3. Its encrypted backup artifact is named `one-ai-release-keystore-encrypted-backup`. The owner reports downloading that backup.

The key-generation workflow is deliberately one-time. **Never run it again.** The artifact currently expires on 10 March 2027. The current signed-build workflow retrieves that encrypted artifact from run 48553117745, so this is a temporary retrieval path—not yet permanent storage. Before that date, move the encrypted backup to a durable owner-controlled location and update the workflow to retrieve it there.

## Required repository secrets

These four secrets were created by the owner and must remain unchanged:

- `ONEAI_RELEASE_KEYSTORE_PASSWORD` — at least 20 characters.
- `ONEAI_RELEASE_KEY_ALIAS` — the alias used when the key was created (expected value: `oneai-release`).
- `ONEAI_RELEASE_KEY_PASSWORD` — at least 20 characters.
- `ONEAI_RELEASE_BACKUP_PASSPHRASE` — at least 32 characters; decrypts the backup.

Never paste any secret into chat, source files, workflow inputs, or logs. Do not expose the decrypted JKS file.

## What has been prepared

- `app/build.gradle.kts` now defines a dedicated `oneAiRelease` signing configuration. It reads the keystore path and passwords from environment variables. Debug builds continue to use Android's debug signing.
- `.github/workflows/build-signed-release-candidate.yml` is manual-only and restricted to `foundation/bubble-panel-gestures`. It requires the exact confirmation phrase `BUILD-ONEAI-SIGNED-RELEASE-CANDIDATE`.
- If manually authorized and run, the workflow downloads the encrypted backup from the successful generation run, decrypts it only on the temporary GitHub runner, checks the keystore alias and compares the recovered public certificate, builds only `:app:assembleCoreRelease`, verifies the APK signer fingerprint, creates a SHA-256 checksum, uploads a 30-day candidate artifact, and removes temporary signing material.
- It does not publish a GitHub Release or merge anything into `main`.

## Important limitations and next actions

1. The 90-day artifact is only a temporary source for the build workflow. Establish durable secure storage before 10 March 2027; do not rely on this artifact as permanent storage.
2. The workflow has not been run and no signed APK has been built. Running it requires a separate explicit owner authorization.
3. The current app version remains `0.2.0` / version code `2`. The proposed first official version is `1.0.0` / code `3`, but version changes are deferred until release-candidate review.
4. A debug-installed app may not accept an update signed with the new permanent release key. Plan the first debug-to-release transition and protect user data before any uninstall.
5. The capabilities flavor has a different application ID and is not the consumer Core release target.

## Recovery

On a trusted computer, decrypt `oneai-release.jks.gpg` with GPG using `ONEAI_RELEASE_BACKUP_PASSPHRASE`. The resulting JKS also requires the keystore password, key password, and alias. The PEM certificate and fingerprint are public verification material. Keep the encrypted backup and its passphrase in separate secure locations.
