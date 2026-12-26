# What runs where

[Home](../README.md) · [Developer guide](develop.md)

| Component | Role | What it does not imply |
| --- | --- | --- |
| Desktop | Native chat, projects, tabs, active/favorite models, result cards and extension views | A receipt is not a substitute for checking the output document. |
| Workstation | Local companion process for model requests and scoped tool operations | It is not a hosted FoxStudio inference service. |
| Local engine | llama.cpp executes supported GGUF models on the machine | Weights, unlimited context and support for every GGUF architecture are not included. |
| Cloud provider | Optional remote inference through a configured API | “Local-first” does not make a cloud request private from its recipient. |
| Extension | Optional separate program or declarative resource, depending on type | A third-party native executable is not confined by a complete OS sandbox. |

**Chat over a project.** Attach only the folder relevant to your task. Ask the agent to list the candidate files before opening them, then verify its source choice. For a document task, name the template and desired output format. Open the finished document and check the title page, page breaks and illustrations. External document authoring helpers are not bundled in the public Mac ZIP.

**Offline vs connected.** Local inference needs no provider credential. Downloads, web search, remote providers, marketplaces and extensions may contact other services. Selecting cloud inference can transmit conversation and approved file contents to that provider. Keep secrets out of cloud prompts and untrusted extensions. Do not treat ordinary chat storage as encrypted simply because it is local.

**Working with a long-running task.** Read the tool activity to distinguish “the model answered” from “the tool finished.” A follow-up can add a constraint while work is under way. Check what actually ran before repeating a file operation after a disconnect.

**Version boundaries.** The 1.3-series Mac client and the 1.2 Windows release are not a feature-parity promise. Development branches, design mockups, optional external tools and third-party catalogs are not evidence that a feature ships. For exact artifacts and known limits, read the notes attached to the version you downloaded.
