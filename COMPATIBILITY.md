# Weldcome compatibility

## Linux x86-64: tested Welder installations

Weldcome installs its own Familiar interface and renderer beside an existing Welder installation. On opening **Familiar**, those Weldcome binaries and their selected tools take precedence. It does not merge features from the installed Welder version into Familiar.

The compatibility matrix covers these **20 exact upstream Linux x86-64 prerelease packages**. The installer identifies each package using both its Welder CLI and UI SHA-256 fingerprints, not its displayed version number. A repack, modified build, mixed pair or newer release is not covered merely because its version number looks familiar.

| Official Welder releases | Installer smoke tests |
| --- | --- |
| [0.1.2], [0.1.3], [0.1.4], [0.1.6], [0.1.7], [0.1.8], [0.1.9] | Install, launch with a synthetic scene, repair, uninstall and launch stock Welder |
| [0.2.0], [0.2.1], [0.2.2], [0.2.3], [0.2.4], [0.2.5], [0.2.6], [0.2.7], [0.2.8], [0.2.9] | Same checks |
| [0.3.0], [0.3.1], [0.3.2] | Same checks |

[0.1.2]: https://github.com/weldereffects/welder/releases/tag/v0.1.2
[0.1.3]: https://github.com/weldereffects/welder/releases/tag/v0.1.3
[0.1.4]: https://github.com/weldereffects/welder/releases/tag/v0.1.4
[0.1.6]: https://github.com/weldereffects/welder/releases/tag/v0.1.6
[0.1.7]: https://github.com/weldereffects/welder/releases/tag/v0.1.7
[0.1.8]: https://github.com/weldereffects/welder/releases/tag/v0.1.8
[0.1.9]: https://github.com/weldereffects/welder/releases/tag/v0.1.9
[0.2.0]: https://github.com/weldereffects/welder/releases/tag/v0.2.0
[0.2.1]: https://github.com/weldereffects/welder/releases/tag/v0.2.1
[0.2.2]: https://github.com/weldereffects/welder/releases/tag/v0.2.2
[0.2.3]: https://github.com/weldereffects/welder/releases/tag/v0.2.3
[0.2.4]: https://github.com/weldereffects/welder/releases/tag/v0.2.4
[0.2.5]: https://github.com/weldereffects/welder/releases/tag/v0.2.5
[0.2.6]: https://github.com/weldereffects/welder/releases/tag/v0.2.6
[0.2.7]: https://github.com/weldereffects/welder/releases/tag/v0.2.7
[0.2.8]: https://github.com/weldereffects/welder/releases/tag/v0.2.8
[0.2.9]: https://github.com/weldereffects/welder/releases/tag/v0.2.9
[0.3.0]: https://github.com/weldereffects/welder/releases/tag/v0.3.0
[0.3.1]: https://github.com/weldereffects/welder/releases/tag/v0.3.1
[0.3.2]: https://github.com/weldereffects/welder/releases/tag/v0.3.2

The complete package is identified in the [release notes](https://github.com/opusbraindeveloper/Weldcome/releases). The detailed Linux profile-switching and recovery checks use the 0.2.9 and 0.3.2 reference hosts. These are installation and launch checks, not all-node or project interchange tests. The checks do not certify Wayland, a fresh model download, CUDA inference or every distribution. The installer keeps the explicit warning and opt-in for builds whose fingerprints do not match.

### Linux modes

| Mode | What runs | Which tools are loaded |
| --- | --- | --- |
| **Familiar** | Weldcome interface and renderer | The selected Familiar Tools and Partial Survival Toolkit can be loaded. |
| **Studio** | Weldcome’s alternate interface | Managed Familiar Tools and Toolkit are not inherited from a running Familiar session. |
| **Original Welder** | The stock Welder installation | No managed Weldcome tools or environment overrides are inherited, including when launched from the Familiar manager. User-supplied gizmo paths are retained. |

These modes are not wholly separate user profiles. Common preferences, such as recent files, can still be shared. Keep a copy of a project before opening it in an engine that may not recognize its nodes.

### Familiar Viewer

The top toolbar uses three compact groups: channel and display controls at the left, A/B comparison centered in the available space, and Viewer actions at the right. Resizing changes the gaps **between** the groups, not the size or internal spacing of their controls. At narrower widths the existing compact controls remain available. The lower control row keeps its own behavior.

![Synthetic Linux workspace: fixed channel controls on the left, centered A/B comparison, Viewer actions on the right](viewer-toolbar-groups.png)

*Linux reference capture using a synthetic scene. It illustrates the spacing, not validation of another platform.*

### Familiar modular panes

The [pane and workspace guide](WORKSPACE-PANES.md) separates modular app panes from opt-in per-node Floating Panels. Docking a group, all five drop zones, named-tab drag, blank-strip menus and moving a native window across displays were exercised in Linux X11 on two virtual displays. The normal workflow also passed acceptance on a Linux workstation. This is separate from the 20-host installer matrix; it does not certify every display, mixed-DPI setup or window manager, and is not evidence of native Windows or macOS pane behavior.

## macOS and Windows

These are **standalone packages**, not overlays of a stock Welder host. The Linux matrix above does not apply to them.

- **[macOS](MACOS.md):** Apple Silicon, macOS 26 or later. No Intel support claim. Ad hoc signed, not notarized. See the exact release notes for native verification of the asset you downloaded.
- **[Windows](WINDOWS-PREVIEW.md):** x64 CPU preview, intended for Windows 10/11. Wine checks are not native Windows validation. See the exact release notes for installation, renderer and codec coverage.

[Getting started](GETTING-STARTED.md) · [Source and verification](SOURCE-AND-VERIFICATION.md) · [Project portal](PROJECT-PORTAL.md)

Maintained by **OPUS BRAIN DEV**.
