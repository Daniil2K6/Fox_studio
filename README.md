# FoxStudio Desktop

[Русский](README.ru.md) · [Downloads](https://github.com/Daniil2K6/Fox_studio/releases) · [Developer guide](docs/develop.md)

Run a local GGUF language model, talk to an API provider, or give an AI agent a folder to work in. FoxStudio puts chat, model selection, tool activity and file results in one native desktop window. The Apple Silicon distribution includes the Workstation and llama.cpp engine, **not** model weights.

### Get started

1. **Apple Silicon Mac, macOS 13.3+:** download [FoxStudio 1.4.0](https://github.com/Daniil2K6/Fox_studio/releases/tag/v1.4.0), the macOS ARM64 ZIP and SHA256SUMS. **Windows x64:** use [1.2.0](https://github.com/Daniil2K6/Fox_studio/releases/tag/v1.2.0); 1.4 is currently Mac only.
2. [Verify the download and open the app](docs/install.md). No Git checkout or separate inference service is required. The bundle is ad-hoc signed, not Apple-notarized.
3. In the model manager, select a folder containing a compatible GGUF or connect a cloud API provider. Enable a model, select it in a new chat and send a short message. On a clean Mac, the default model library is in FoxStudio_Data/Models in your home directory.

### What's new in 1.4

- Chat, Work and Agent modes are separate from permission profiles.
- Settings, model catalog and extension manager have been reorganized.
- A task can receive additional messages while it runs; inspect confirmed tool results before relying on them.
- Model context recommendations, reusable compatible context and external engine support have been improved.

The bundled inference helper is the reviewed llama.cpp b13526 pin; newer engine-specific model architectures and optional external runtimes may require a compatible separately installed component. Private integrations and model weights are not included. Release-specific limits are in the release notes.

[Historical 1.3.1 screenshots](https://github.com/Daniil2K6/Fox_studio/releases/tag/v1.3.1) do not represent the current interface.

### Choose a workflow

| If you want to… | Start here |
| --- | --- |
| Keep a conversation on your own hardware | Choose a local model. Leave web search and external integrations off. |
| Compare models without moving a project | Enable models in the manager; select the one you need in chat. |
| Work on files with an agent | Connect a project folder, choose the appropriate mode, then inspect the tool log and open the resulting file. |
| Add a small tool window | Build a [workspace extension](docs/develop.md) with a declarative view; no Core checkout required. |

[Capabilities, boundaries and privacy](docs/workflows.md) · [Installation and troubleshooting](docs/install.md) · [Extension, skill, plugin and MCP examples](docs/develop.md)

This repository distributes the desktop app and public integration material. GitHub's automatic **Source code** links are archives of this repository, not the application source. Third-party notices and licenses are included with the binary.
