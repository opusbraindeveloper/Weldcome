# Getting started with Weldcome

Weldcome adds the **Familiar** workspace and optional tools to Welder. [Find your installer in the latest release](https://github.com/opusbraindeveloper/Weldcome/releases/latest), then choose **one** package for your operating system.

Install [official Welder](https://github.com/weldereffects/welder/releases) first; use the detected folder or **Browse**, then choose your components. Weldcome is a separate app. A valid but unverified version can continue after a warning. For older packages, follow their release notes.

| Platform | Start here | What to expect |
|---|---|---|
| Linux x86-64 | Extract the Linux ZIP and run `install.sh`. Browse to your Welder folder. Start with **Familiar skin** and **Familiar tools**. | Check the [20 exact Linux host packages](COMPATIBILITY.md). Exact installation and repair in 1.0.3 were verified on 0.2.9 and 0.3.2. |
| macOS 26+ · Apple Silicon | In Finder, copy **Install Weldcome.app** from the DMG to your Desktop, eject the DMG and open the copy. If blocked, follow the Mac guide. Confirm the detected Welder or choose **Browse**, select your components, then click **Open Weldcome**. | [Mac Preview guide](MACOS.md): Apple Silicon only; Apple Command Line Tools and Python 3.9+. |
| Windows 10/11 x64 | Run the CPU preview Setup and launch via the Start menu. | [Windows preview guide](WINDOWS-PREVIEW.md): CPU Preview. Tested in Wine; native Windows desktop testing is pending. |

The [1.0.4 release](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.4) includes the new Mac DMG and the unchanged 1.0.3 installers for Linux and Windows. If you already installed 1.0.3 on Linux or Windows, you do not need to reinstall.

Open official Welder from its existing launcher. **Studio**, where offered, is a Weldcome interface, not the stock app.

For a normal install you do not need the source ZIP or the checksum file. For optional integrity checks and build provenance, see [Source and verification](SOURCE-AND-VERIFICATION.md). Keep your platform security protections enabled. Keep production scenes and source media outside the installation folder.

## Your first comp

1. Open a blank project and add a Read with a shareable image, or use a Constant.
2. In the node graph press **Tab**, type **Blur**, and connect the source. Add the result to the Viewer.
3. Double-click Blur to open **Properties**. Change the size and observe the Viewer.
4. To compare two nodes side by side, enable **Weldcome → Floating Panels** or close the Properties tab. Open each node’s properties. Bring Properties back from **Workspace** to dock new panels without closing the existing floating panels.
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
