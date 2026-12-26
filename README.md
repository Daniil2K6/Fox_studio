# FoxStudio Desktop

[Русский](README.ru.md) · [Downloads](https://github.com/Daniil2K6/Fox_studio/releases) · [Developer guide](docs/develop.md)

Run a local GGUF language model, talk to an API provider, or give an AI agent a folder to work in. FoxStudio puts chat, model selection, tool activity and file results in one native desktop window. The Apple Silicon distribution includes the Workstation and llama.cpp engine, **not** model weights.

### Get started

1. **Apple Silicon Mac, macOS 13.3+:** download the macOS ARM64 ZIP and its checksum from [Releases](https://github.com/Daniil2K6/Fox_studio/releases). For a stable build choose [1.3.0](https://github.com/Daniil2K6/Fox_studio/releases/tag/v1.3.0). **Windows x64:** use [1.2.0](https://github.com/Daniil2K6/Fox_studio/releases/tag/v1.2.0); these 1.3-series instructions describe the Mac build.
2. [Verify the download and open the app](docs/install.md). No Git checkout or separate inference service is required.
3. In the model manager, select a folder containing a compatible GGUF or connect a cloud API provider. Enable a model, select it in a new chat and send a short message. For local inference, start with a model that fits available memory.

**Trying the [1.3.1 pre-release](https://github.com/Daniil2K6/Fox_studio/releases/tag/v1.3.1)?** On a clean install, put GGUF files in `~/FoxStudio/Models`. Existing configured libraries stay in place. Use the shield beside **New chat** for an encrypted conversation, or [import ordinary chat text](docs/install.md#from-another-foxstudio-profile) from another profile.

### Screenshots

![FoxStudio 1.3.1 on Apple Silicon: new chat and encrypted-chat shield](docs/screenshots/foxstudio-1.3.1-first-launch.png)

*Actual 1.3.1 pre-release, clean test profile.* [View an upgraded profile with a demonstration conversation](docs/screenshots/foxstudio-1.3.1-upgraded-profile.png).

### Choose a workflow

| If you want to… | Start here |
| --- | --- |
| Keep a conversation on your own hardware | Choose a local model. Leave web search and external integrations off. |
| Compare models without moving a project | Enable models in the manager; select the one you need in chat. |
| Work on files with an agent | Connect a project folder, choose the appropriate mode, then inspect the tool log and open the resulting file. |
| Add a small tool window | Build a [workspace extension](docs/develop.md) with a declarative view; no Core checkout required. |

[Capabilities, boundaries and privacy](docs/workflows.md) · [Installation and troubleshooting](docs/install.md) · [Extension, skill, plugin and MCP examples](docs/develop.md)

This repository distributes the desktop app and public integration material. GitHub's automatic **Source code** links are archives of this repository, not the application source. Third-party notices and licenses are included with the binary.
