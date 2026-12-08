![Original Weldcome splash: Feels like home](Weldcome.png)

# Weldcome

A Familiar compositing workspace for Welder. Choose a skin and optional tools, keep a docked or floating panel layout, and test the tools you rely on with your own scenes.

**[Download Weldcome 1.0.1](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1)** · [Project portal & coverage](PROJECT-PORTAL.md) · [Builds, licenses & verification](SOURCE-AND-VERIFICATION.md) · [Report an issue](https://github.com/opusbraindeveloper/Weldcome/issues/new)

[English](PROJECT-PORTAL.md#en) · [Español](PROJECT-PORTAL.md#es) · [Français](PROJECT-PORTAL.md#fr) · [Deutsch](PROJECT-PORTAL.md#de) · [Italiano](PROJECT-PORTAL.md#it) · [Português](PROJECT-PORTAL.md#pt) · [Русский](PROJECT-PORTAL.md#ru) · [简体中文](PROJECT-PORTAL.md#zh) · [日本語](PROJECT-PORTAL.md#ja) · [한국어](PROJECT-PORTAL.md#ko)

## Choose your build

| Platform | Start here | Verification and scope |
| --- | --- | --- |
| **Linux x86-64** | [Linux ZIP](https://github.com/opusbraindeveloper/Weldcome/releases/download/v1.0.1/weldcome-manager-1.0.1-rc5-linux-x86_64.zip). Extract it and run `install.sh`. Pick your Welder folder and components. | Tested with the official Welder **0.2.9** host. Linux is the reference build. |
| **macOS 26+ · Apple Silicon** | [Mac ZIP](https://github.com/opusbraindeveloper/Weldcome/releases/download/v1.0.1/Weldcome-v776-macOS-Apple-Silicon.zip). Extract it and follow the included instructions. [Mac setup guide](MACOS.md). Requires Python 3.9 or later and Apple Command Line Tools. | Native testing reported. Ad hoc signed, not notarized. No Intel build or validated GPU/model workflow. |
| **Windows 10/11 x64 · CPU preview** | [Windows Setup](https://github.com/opusbraindeveloper/Weldcome/releases/download/v1.0.1/Weldcome-Setup-1.0.1-win-preview2-x64.exe). Run it as a regular user. It installs Weldcome separately from stock Welder. | Verified in Wine; native Windows validation pending. See the [preview guide](WINDOWS-PREVIEW.md) for codec and feature limits. |

Choose the asset for your platform on the single release page. For an ordinary install, download only that installer/archive. The corresponding source archives and SHA-256 manifest are provided separately for development and integrity checks.

## In the Familiar workspace

- **Floating Panels** stay off by default. Enable them from **Weldcome → Floating Panels**.
- **Numeric fields** support caret-position adjustments with Up and Down without removing mouse-wheel editing.
- **Image edges** extend in new Blur, Sharpen, Defocus, EdgeBlur and Dilate nodes. Crop with **Black Outside** still supplies explicit black. Saved nodes keep their existing behavior. Supported `.nk` exchange preserves the stored edge policy; full format round-trip parity is not claimed.
- **Viewer and Read** make better use of toolbar width and open folders with a single click. Single-clicking a file selects it.
- **Optional packs** track 43 Familiar node shortcuts and 82 of 292 Survival Toolkit gizmos in the reference catalog. Catalog inclusion is not a claim that every tool or setting is supported on all platforms.
- **Corridor Key (Linux)** includes verified bootstrap and model-only retry. Allow about 13 GB plus temporary space for optional models. A full fresh download and CUDA inference were not repeated as part of installer QA.

## Gallery

[![Familiar workspace with Viewer, timeline, node graph and docked properties](familiar-workspace.png)](familiar-workspace.png)

*The Familiar workspace on Linux: Viewer, timeline, node graph and docked node controls.*

| Working with nodes | Managing the workspace |
| --- | --- |
| [![Blur controls in docked Properties](node-properties.png)](node-properties.png) | [![Separate Blur and Sharpen properties windows](floating-panels.png)](floating-panels.png) |
| **Docked properties.** Inspect the selected node without leaving the graph. | **Floating Panels.** Open separate properties windows for the nodes you want to compare. |
| [![Tab search in the node graph](node-search.png)](node-search.png) | [![Weldcome menu showing floating panels and extensions](weldcome-menu.png)](weldcome-menu.png) |
| **Node search.** Press Tab over the graph to find and add a node. | **Weldcome menu.** Toggle floating panels, manage extensions or restore the previous setup. |

### Linux installer

[![Weldcome Manager folder selector and five component options](manager-linux.png)](manager-linux.png)

Choose the Welder folder, then pick the skin and optional packs. These are real captures from the Linux 1.0.1 package with a synthetic demo scene. The macOS and Windows installers have different interfaces.

## Test or contribute

Start with the [coverage tables](PROJECT-PORTAL.md#familiar-inventory) or the [searchable portal](Weldcome-Portal.html) (download and open the HTML). For a report, include the release asset name, platform and version, steps, expected and actual output, and a minimal shareable scene. In screenshots, use test media and hide private paths, usernames, notifications and anything unrelated. Do not send production plates or credentials.

The repository license and component-specific terms apply separately; see [LICENSE](LICENSE) and [source and verification](SOURCE-AND-VERIFICATION.md).

<picture><source media="(prefers-color-scheme: dark)" srcset="weldcome-light.png"><img src="weldcome-dark.png" width="180" alt="Weldcome wordmark"></picture>

Maintained by **OPUS BRAIN DEV**.
