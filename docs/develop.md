# Extend FoxStudio without building Core

[Home](../README.md) · [Runtime and privacy](workflows.md)

Pick the smallest integration that does what you need:

| Goal | Format | Boundary |
| --- | --- | --- |
| Add a tool window with buttons and state | Native workspace extension, manifest v1 + executable | Extension API 1.0; host renders a declarative tree |
| Add reusable written guidance | Markdown skill, YAML frontmatter | Data interpreted by the model, not executable code |
| Add a reusable prompt button | Declarative JSON chat plugin v1 | A panel action composes a prompt, not a shell command |
| Exchange structured tools with another process | MCP | A known server and compatible host transport are required; a GitHub URL is not consent to run arbitrary code |

### 1 · Build a working tab

The [Status tab](../examples/status-tab/) asks for **workspace.register only**. It owns a counter; FoxStudio draws the label and button. It neither contacts a provider nor reads your chats.

1. Copy the example locally. With Python 3 installed on macOS, run `python3 examples/status-tab/test_status.py` from the repository root. This test simulates a host, performs initialization, sends a click, checks the updated label and sends shutdown. It does not install anything.
2. Stage the package:
   ```sh
   mkdir -p sample-status/bin
   cp examples/status-tab/manifest.json sample-status/
   cp examples/status-tab/status.py sample-status/bin/status-tab
   chmod +x sample-status/bin/status-tab
   ```
3. In a **test profile** with an explicitly isolated data directory, put the staged folder under that profile's `fox-plugins/`, so the manifest is at `fox-plugins/sample-status/manifest.json`. Restart the test app to discover it. From the extensions catalog, enable Status tab and grant its workspace permission. Open its tab and press **Run a check**: the counter increases by one. Do not copy over an existing production package or modify settings to grant permissions.
4. To make a second view, use a distinct workspace ID. To change only the contents of the first view, reuse its ID and send `workspace.update`. You own this extension's view and state, **not** arbitrary host widgets or the main window layout.

**Wire contract.** The host launches the relative entrypoint, sets `FOXSTUDIO_IPC_ENDPOINT`, `FOXSTUDIO_EXTENSION_ID`, `FOXSTUDIO_EXTENSION_API_VERSION` and `FOXSTUDIO_EXTENSION_PROTOCOL_VERSION`. The process connects to the endpoint (Unix-domain socket on macOS); exchange UTF-8 JSON-RPC 2.0 messages, one per line. Send `initialize` first, with extensionId/apiVersion/protocolVersion from the environment, and verify the host reply. Register a workspace with `workspaceId`, `title`, and `view`; wait for `accepted: true`. Handle `workspace.event` clicks and input changes by target ID, then respond with a new view. Release resources on shutdown or EOF. Keep request IDs distinct and handle errors as errors.

A view can use columns, rows, cards, labels, Markdown, code, buttons, input fields, lists or progress. HTML/JavaScript is not a substitute for the view protocol. Other host calls, such as `host.models.list` and scoped workspace access, need the matching grants. Do not ask for permissions the extension does not use.

**Distribution.** The sample script is a *developer* entrypoint and needs Python 3 on PATH. For normal users ship a self-contained executable for the named OS and architecture. Put the manifest and executable in the same package at the documented relative locations, preserve executable permissions, and distribute a versioned archive and checksum. Do not instruct users to run random setup scripts. A native process runs with the OS rights of the current account; separation from Core is not an OS sandbox.

### 2 · Write a skill or declarative chat plugin

[Meeting summary](../examples/summary-skill/SKILL.md) contains YAML delimiters, a name and description, and a short instruction body. Change only the body to adapt it for another task. [Decision review](../examples/review-panel/foxstudio-plugin.json) is a version-1 JSON manifest: `kind: plugin`, name, and a panel containing labeled prompt actions. It cannot register a native tab or execute scripts.

On a host that supports these imports, choose **Import SKILL.md** or **Import JSON plugin**, select the file and enable it for the intended chat. Both samples have been checked against the compatible resource registry, including retrieving the selected skill text and panel action. **Historical public Mac 1.3.0 and 1.3.1 limitation:** the bundled Workstation rejected the install request. Seeing an Import control is not proof of working import. Do not copy files into a protected store or change permissions to work around that failure.

### 3 · Integrate an MCP tool

MCP is distinct from the workspace UI protocol: the example workspace above will **not** become a model tool just by changing its extension manifest. An MCP host negotiates a protocol version via `initialize`, sends `notifications/initialized`, lists tools with `tools/list`, and invokes a declared tool name with arguments matching its input schema. The caller must handle rejected requests and unavailable tools.

The public Mac Workstation contains a built-in text statistics MCP server. Its handshake, discovery and counting of a two-word sample were exercised without a model. See the [standalone smoke client](../examples/check-mcp.py). On a Mac with Python 3 and the official app installed, run:

```sh
python3 examples/check-mcp.py /Applications/FoxStudio.app
```

This launches a *new* built-in MCP child only and closes it on EOF. It does not access a running chat, credentials, or model weights. A custom MCP server cannot assume discovery just because it speaks the same transport: the public build is not documented as an unrestricted MCP server launcher.
