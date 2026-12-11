<p align="center">
  <img src="Weldcome.png" alt="Weldcome. Feels like home." width="960">
</p>

<h1 align="center">Weldcome</h1>
<p align="center"><strong>A Familiar compositing workspace for Welder.</strong><br>Shape the workspace you want, add the tools you need, and keep the original workflow within reach.</p>

<p align="center">
  <a href="https://github.com/opusbraindeveloper/Weldcome/releases/latest"><strong>Downloads</strong></a> ·
  <a href="GETTING-STARTED.md">Get started</a> ·
  <a href="SHOWCASE.md">Showcases</a> ·
  <a href="DOCUMENTATION.md">Documentation</a> ·
  <a href="https://github.com/opusbraindeveloper/Weldcome/issues">Issues</a>
</p>

[English](PROJECT-PORTAL.md#en) · [Español](PROJECT-PORTAL.md#es) · [Français](PROJECT-PORTAL.md#fr) · [Deutsch](PROJECT-PORTAL.md#de) · [Italiano](PROJECT-PORTAL.md#it) · [Português](PROJECT-PORTAL.md#pt) · [Русский](PROJECT-PORTAL.md#ru) · [简体中文](PROJECT-PORTAL.md#zh) · [日本語](PROJECT-PORTAL.md#ja) · [한국어](PROJECT-PORTAL.md#ko)

<p align="center">
  <a href="SHOWCASE.md"><img src="workspace-demo.gif" alt="Short real Linux demo: node search and Weldcome menu" width="800"></a><br>
  <em>Weldcome 1.0.1 on Linux. Real interface, synthetic scene. <a href="SHOWCASE.md">Open the examples and stills.</a></em>
</p>

## What Weldcome does

Weldcome is a skin, a manager and an optional set of tools for the open-source Welder compositor. **Familiar** includes [modular workspace panes](WORKSPACE-PANES.md), optional per-node Floating Panels, and improvements to numeric fields, the Read browser and the Viewer. Component choices and the exact installation model vary by platform.

## Get started

Install [official Welder](https://github.com/weldereffects/welder/releases) separately first. Weldcome detects it or lets you browse to it, then installs as a separate add-on. The [latest Weldcome release](https://github.com/opusbraindeveloper/Weldcome/releases/latest) has all three installers. For older packages, follow their release notes.

| Platform | Download and run | What is verified |
| --- | --- | --- |
| **Linux x86-64** | [Linux ZIP from the release](https://github.com/opusbraindeveloper/Weldcome/releases/latest#assets) → extract → `install.sh`. Pick the Welder folder and desired components. | [20 official x86-64 hosts](COMPATIBILITY.md#linux-x86-64-tested-welder-installations) in the compatibility matrix. Testing is scoped to the listed packages. |
| **macOS 26+ · Apple Silicon** | [Mac DMG from the release](https://github.com/opusbraindeveloper/Weldcome/releases/latest#assets) → copy **Install Weldcome.app** to your Desktop, eject the DMG and open the copy → select your components → **Open Weldcome**. [Mac guide](MACOS.md). | **Preview.** Ad hoc signed, not notarized. Copy-first installation confirmed in a user test; full desktop validation is pending. |
| **Windows 10/11 x64 · CPU preview** | [Windows Setup from the release](https://github.com/opusbraindeveloper/Weldcome/releases/latest#assets) → run Setup → launch from Start. | **CPU Preview.** Tested in Wine, not on native Windows. [Preview limits](WINDOWS-PREVIEW.md). |

Download only the installer for a normal install. The matching sources and optional checksum manifest are on the [same release](https://github.com/opusbraindeveloper/Weldcome/releases/latest). Open [Getting started](GETTING-STARTED.md) for your first comp.

## Showcases

[![Familiar workspace and connected node graph](feature-workspace.webp)](SHOWCASE.md#01--follow-a-small-comp)

| [Arrange panes across displays](SHOWCASE.md#06--dock-a-pane-or-move-it-to-another-display) |
| --- |
| [![Orange dashed preview as a Familiar pane is docked on the left](pane-docking-preview.png)](WORKSPACE-PANES.md) |

| Compare node controls | Explore in 3D |
| --- | --- |
| [![Floating Blur and Sharpen panels](feature-floating.webp)](SHOWCASE.md#03--compare-two-properties-windows) | [![Textured Card and Camera in the Viewer](feature-three-d.webp)](SHOWCASE.md#04--look-around-a-simple-3d-scene) |

[See the node graph, manager and remaining screenshots](SHOWCASE.md) · [Download the two demo scenes](Weldcome-Demo-Scenes.zip).

## How it fits together

| Component | Purpose | Scope |
| --- | --- | --- |
| **Manager / installer** | Choose which pieces to install and maintain. | Weldcome installs as a separate add-on on all three platforms. The original Welder remains unchanged. |
| **Familiar skin** | Move, group and split app panes; save layouts and choose a startup workspace. | Individual node Floating Panels are separate and **off by default**. Enable them from **Weldcome → Floating Panels**. |
| **Familiar Tools** | **43 shortcuts** in the reference installer. | Shortcut count is not a port count. See [Familiar inventory](PROJECT-PORTAL.md#familiar-inventory) for native ports, mappings and exceptions. |
| **Partial Survival Toolkit** | **82 of 292 tracked entries** in the reference catalog (81 included + DeepSer with follow-up). | **210 are outside the installer catalog.** They are not a count of missing engine nodes and are not silently installed. |
| **Corridor Key** | Optional keying workflow and model bootstrap on supported packages. | Linux bootstrap and retry verified; fresh full download and CUDA inference were not repeated. Budget about 13 GB plus temporary space for optional files. |

Full feature parity is not claimed. A node that ships may still need more validation. See [coverage and progress](PROJECT-PORTAL.md), [known differences](FAQ.md) and [what changed](CHANGELOG.md).

## Documentation

| I want to… | Read |
| --- | --- |
| Install and build my first comp | [Getting started](GETTING-STARTED.md) |
| Dock a pane or save a startup workspace | [Familiar workspace](WORKSPACE-PANES.md) |
| Browse screenshots and replay the examples | [Showcases](SHOWCASE.md) |
| Check whether a tool is included or needs more testing | [Project portal](PROJECT-PORTAL.md) · [Searchable HTML](Weldcome-Portal.html) |
| Check my Welder version or understand Familiar / Studio / Original | [Compatibility](COMPATIBILITY.md) |
| Understand the packages, build sources and licenses | [Source and verification](SOURCE-AND-VERIFICATION.md) |
| Fix a common problem | [Questions and troubleshooting](FAQ.md) |

## Contributing

Want to add a skin, a tool or a missing gizmo, or test a build on your platform? Start with [Contributing](CONTRIBUTING.md). Use a small scene with shareable media and report the exact platform, steps and observed result. [Open an issue](https://github.com/opusbraindeveloper/Weldcome/issues/new) · [Security reports](SECURITY.md).

## License

See [LICENSE](LICENSE) and [component-specific licenses and source instructions](SOURCE-AND-VERIFICATION.md).

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="weldcome-light.png">
    <img src="weldcome-dark.png" width="150" alt="Weldcome wordmark">
  </picture><br><strong>OPUS BRAIN DEV</strong>
</p>
