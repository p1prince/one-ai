# ONE AI — Permanent Release Keystore Setup

## Purpose and current status

This procedure is designed for the owner to operate from a phone using GitHub Actions. The workflow at `.github/workflows/prepare-release-keystore.yml` runs only when manually dispatched on `foundation/bubble-panel-gestures` with the exact confirmation phrase.

**Adding this workflow does not create a keystore.** It does not build an APK, configure Gradle release signing, change GitHub secrets, merge branches, or publish a release. Those remain separate steps and approvals.

The workflow is deliberately one-time. It checks the workflow's run history and refuses to generate another key after a successful generation run. Never try to create a replacement key as a troubleshooting step.

## Before running it: create four GitHub Actions secrets

On GitHub in your phone browser:

1. Open the `p1prince/one-ai` repository.
2. Open **Settings → Secrets and variables → Actions**.
3. Under **Repository secrets**, choose **New repository secret** for each item below.
4. Generate unique random values with a reputable password manager. Do not reuse your GitHub password or AI-provider passwords.
5. Do not paste any of these values into ChatGPT, an issue, a commit, or a workflow input.

| Secret name | Value requirements | Purpose |
|---|---|---|
| `ONEAI_RELEASE_KEYSTORE_PASSWORD` | Random, at least 20 characters | Protects the JKS keystore container |
| `ONEAI_RELEASE_KEY_ALIAS` | 1–40 characters; letters, numbers, dot, underscore or hyphen | Alias identifying the signing key |
| `ONEAI_RELEASE_KEY_PASSWORD` | Random, at least 20 characters | Protects the private key entry |
| `ONEAI_RELEASE_BACKUP_PASSPHRASE` | Unique random passphrase, at least 32 characters | Encrypts the downloadable backup |

Save all four values in your password manager before proceeding. The alias is not normally a secret, but storing it with the other signing details avoids losing it. The backup passphrase must be different from both key passwords.

## Generate the keystore — only after the owner is ready

1. Confirm all four repository secrets have been saved correctly.
2. Open the repository's **Actions** tab.
3. Select **Prepare ONE AI Release Keystore**.
4. Choose **Run workflow** and select branch `foundation/bubble-panel-gestures`.
5. In the confirmation field, enter exactly `GENERATE-ONEAI-RELEASE-KEY`.
6. Start the workflow once and wait for it to finish successfully.
7. Download the artifact named `one-ai-release-keystore-encrypted-backup` immediately and save it in at least two secure locations on your phone or trusted storage.

The artifact contains only:
- The JKS keystore encrypted with the separate backup passphrase using GPG symmetric AES-256 encryption.
- The public signing certificate and its SHA-256 fingerprint.
- A checksum file and recovery notes.

The unencrypted JKS file is not uploaded as an artifact. The GitHub-hosted runner is temporary and the workflow removes its working keystore when the job exits.

**Important:** GitHub Actions artifacts expire after 90 days in this workflow. Download and retain the encrypted backup immediately; do not treat the artifact as the permanent backup. Keep the backup passphrase separate from the encrypted file. Never share the decrypted `.jks` file.

## Recovery and long-term use

To recover the JKS on a trusted computer in the future, use GPG to decrypt `oneai-release.jks.gpg` with `ONEAI_RELEASE_BACKUP_PASSPHRASE`. The recovered JKS then requires the keystore password, key password, and alias saved in your password manager.

The certificate fingerprint is public and can be used to verify that later release APKs use the same signing identity.

The current workflow only generates and backs up the key. **It does not yet connect the keystore to Gradle or the signed release pipeline.** Before release signing is enabled, a separate secure method must be established for the build workflow to retrieve the encrypted keystore and decrypt it with a protected secret. Do not upload the decrypted keystore to the repository or expose it in logs or artifacts. The encrypted artifact's 90-day lifetime must be addressed before relying on it as the build pipeline's long-term source.

## Safety rules

- Never run this workflow a second time after a successful generation. A second key would be a different signing identity and could break all future in-place updates.
- Do not delete the encrypted backup or forget the backup passphrase.
- Do not put any password or private key in source control, workflow inputs, issue comments, pull requests, or chat.
- Do not enable release signing or publish a release until the encrypted backup has been downloaded and independently verified.
- Keep Core package ID `com.oneai.app` unchanged and use the same permanent key for every official release.
- A debug-signed test installation may require a one-time transition plan before installing the first release-signed APK.
