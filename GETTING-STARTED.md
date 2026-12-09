# Getting started with Weldcome

Weldcome adds the **Familiar** workspace and optional tools to Welder. [Find your installer in the official releases](https://github.com/opusbraindeveloper/Weldcome/releases), then choose **one** package for your operating system.

| Platform | Start here | What to expect |
|---|---|---|
| Linux x86-64 | Extract the Linux ZIP and run `install.sh`. Browse to your Welder folder. Start with **Familiar skin** and **Familiar tools**. | Check the [20 exact Linux host packages](COMPATIBILITY.md). The manager links to the 0.2.9 reference and offline copy. |
| macOS 26+ · Apple Silicon | Extract the whole ZIP. Open the manager, use **Install supplied candidate**, then **Open Weldcome**. | [Mac guide](MACOS.md): Apple Silicon only; Python 3.9+ and Apple Command Line Tools. |
| Windows 10/11 x64 | Run the CPU preview Setup and launch via the Start menu. | [Windows preview guide](WINDOWS-PREVIEW.md): standalone CPU preview. See the exact asset’s release notes; Wine does not constitute native Windows validation. |

On Linux, use **Open Original Welder** for the stock app. **Studio** is another Weldcome interface, not the stock app. [What each mode loads](COMPATIBILITY.md#linux-modes).

For a normal install you do not need the source ZIP or the checksum file. For optional integrity checks and build provenance, see [Source and verification](SOURCE-AND-VERIFICATION.md). Keep your platform security protections enabled. Keep production scenes and source media outside the installation folder.

## Your first comp

1. Open a blank project and add a Read with a shareable image, or use a Constant.
2. In the node graph press **Tab**, type **Blur**, and connect the source. Add the result to the Viewer.
3. Double-click Blur to open **Properties**. Change the size and observe the Viewer.
4. To compare two nodes side by side, enable **Weldcome → Floating Panels** and open each node's properties. This setting is off on a fresh install.
5. Save a copy as `.weld`, reopen it, and confirm the Viewer and the adjusted value. If your workflow uses `.nk`, test the particular controls and nodes you need before using it on a production scene.

[See real captures and workflow examples](SHOWCASE.md).

## Arrange your workspace

In Familiar, right-click the tab strip above a pane such as the graph, including its empty area. Use **Float Pane** to detach the whole group. Drag a named tab to move only that tab; use the inner pane handle to dock the group. Drop in the center to attach as tabs or at an edge to split the target in half. Use **Workspace → Save Workspace As…** to name the layout, then **Workspace → Startup Workspace** to make it the default. See the [complete guide](WORKSPACE-PANES.md).

## Optional components

- **Familiar skin:** workspace and interaction changes.
- **Familiar Tools:** add the Familiar shortcuts listed in the [coverage table](PROJECT-PORTAL.md#familiar-inventory). The list is not a full engine feature census.
- **Partial Survival Toolkit:** install the entries listed in the [catalog](PROJECT-PORTAL.md). Entries outside the catalog are not silently installed.
- **Corridor Key:** optional workflow and model setup on supported builds. Full model downloads require consent and about 13 GB plus temporary space on Linux.

On Linux use **Weldcome → Manage Skin & Extensions…** for supported management actions. The Mac manager and Windows Setup are separate. See [Questions and troubleshooting](FAQ.md) if startup, repair, a missing tool or a platform warning gets in the way.

[Documentation index](DOCUMENTATION.md) · [Guía en español](PROJECT-PORTAL.md#es)
