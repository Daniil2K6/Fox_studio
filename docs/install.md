# Install, verify and update

[Home](../README.md) · [Русский быстрый старт](../README.ru.md)

**Choose an asset, not “Source code.”** On an Apple Silicon Mac use the macOS ARM64 ZIP. On an Intel Mac, Windows ARM or Linux, do not install that binary. Windows x64 has a separate [1.2.0 release](https://github.com/Daniil2K6/Fox_studio/releases/tag/v1.2.0). A platform field in an extension manifest does not mean a host release for that platform exists.

1. Download the ZIP and SHA256SUMS from the *same* [release](https://github.com/Daniil2K6/Fox_studio/releases). From the folder containing both, run `shasum -a 256 FoxStudio-1.4.0-macos-arm64.zip` (substitute your actual filename). Compare all 64 hexadecimal characters with the matching line in SHA256SUMS. If different, stop and download again.
2. Expand the ZIP and copy the app to Applications. Open it from Finder. The 1.4.0 Mac build is ad-hoc signed, not Apple-notarized. If Gatekeeper blocks it, verify the release and checksum before considering the individual app in System Settings → Privacy & Security. Do not disable Gatekeeper globally.
3. Open the model manager. Choose an existing model folder containing compatible GGUF weights, enable a model and select it in chat. For a cloud model, connect the actual API provider and select a model from its catalog. A consumer subscription is not an API key.
4. Send a short text question. If the machine runs low on memory, use smaller weights or a shorter context. A successful app launch alone does not establish that a specific model architecture is supported.

**Updating manually.** No publisher key or signed automatic update manifest is provided with 1.4.0. Download and verify the release asset yourself. Back up or export important chats first. Close the copy you intend to replace, keep your models in their existing folder and replace the app bundle, not the data folder. If a chat appears missing, check which edition and profile you opened. Do not copy entire settings folders over each other, move Keychain entries, or delete an old profile hoping the new one will discover it. macOS may renew folder or Keychain permissions when an app's signature changes.

**No results in the model manager?** Verify the folder is readable, points to actual weights rather than an archive, and that you enabled the model. The bundled engine is not a bundled model. Cloud connection problems and local memory errors are different; use a local text-only chat to isolate API issues.

## From another FoxStudio profile

FoxStudio does not automatically merge private and public profiles. To copy **ordinary conversation text**:

1. Click the folder icon in the chat sidebar (tooltip: “Импорт и обновление чатов”). Choose **Из другого профиля FoxStudio…**.
2. Select the source profile folder containing `settings.json`. If it uses file-based storage, keep its adjacent `chat-files/` in place. The source remains separate.
3. Review the proposed import and confirm. Check the copied conversation in the destination before doing anything with the old installation.

Projects, attachment bytes, keys, secret chats and permission grants are not transferred by this action. It is not a full profile backup or a way to recover an encrypted chat. To create a *new* secret chat on macOS, use the shield beside **Новый чат** and follow the system authorization prompt. Do not copy Keychain files.

**Default GGUF library in 1.4.0.** On a clean Mac the app creates `~/FoxStudio_Data/Models/`. Add compatible weights there, or choose another folder in the manager. An explicit selection or populated earlier library takes precedence; keep the old library until the new selection and files have been verified.

**Extension library.** The public Mac app uses FoxStudio_Data/Extensions-Public in your home directory. Existing packages in the prior public profile are eligible for migration; development and personal extension libraries are not imported automatically. Use the extension manager to install a compatible package explicitly.
