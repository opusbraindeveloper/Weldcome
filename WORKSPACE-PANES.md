# Arrange your Familiar workspace

A **pane** is a container for app tabs such as Viewer, Node Graph, Properties or Curve Editor. You can move one tab, carry its entire pane, or spread the workspace across displays. This is separate from the optional Floating Panels setting for individual node properties.

![Familiar Node Graph with an orange dashed preview covering the left half of a docking target](pane-docking-preview.png)

## Move one tab or an entire pane

| I want to… | Use |
| --- | --- |
| Move a single tab | Drag its **named tab**. Any other tabs stay where they are. |
| Move all the tabs in a pane together | Drag its **inner pane handle**. If the pane is docked, choose **Float Pane** first to detach the group. |
| Move a detached pane to another display without docking | Drag its **system window title bar**. This moves the complete window, not a single tab. |
| Add the dragged content to an existing tab group | Drop in the **center** of the target pane. |
| Put the dragged content alongside the target | Drop near its **left, right, top or bottom** edge. The orange dashed preview shows which half the dragged content will occupy. |

The dashed outline updates before you release. If you see the wrong half, keep dragging until the preview covers the side you want.

## Open the pane menu

Right-click **anywhere in the tab strip**, including the space after the tab names. Right-clicking a name targets that tab; right-clicking blank space targets the visible tab for tab-specific actions. This also works in a detached window. When tabs are hidden, right-click the highlighted strip edge to get the same menu.

- **Split Vertical / Split Horizontal:** add a neighbouring pane, provided there is room.
- **Float Pane / Close Pane:** detach or close the group.
- **Float Tab / Close Tab:** detach or close only the targeted tab.
- **Solo Tab:** keep the targeted tab and close the other tabs in that pane. Reopen a panel via **Windows** or return to a saved workspace.
- **Show Tabs:** toggle the tab strip. Use the highlighted edge to show it again.
- **Windows:** place a panel such as Node Graph, Curve Editor or Timeline in the pane; **New Viewer** creates another Viewer.

## Save a layout and choose what opens at startup

1. Arrange your panes, then open **Workspace → Save Workspace As…**. Enter a name, such as **Dual-display comp**, and choose **Save Workspace**.
2. Open **Workspace → Startup Workspace** and choose that name to make it the default. Choose **Last Used** if you prefer Welder to resume the last layout.
3. Use **Workspace → Restore Workspace** to switch to a saved layout now. To overwrite one with your current layout, enter its existing name and choose **Replace Workspace**.

## Floating properties for individual nodes

**Weldcome → Floating Panels** is independent of pane docking and is **off by default**. When enabled, opening node properties creates a separate window for that node. Turn it off to use the standard Properties pane while keeping your modular workspace.

## What was checked

The pane workflows were exercised on Linux X11 using two virtual displays, including moving a detached three-tab pane with its system title, dropping the group into each of the five zones, dragging only one tab, and opening the menu in the blank strip of docked and detached panes. The four edge drops stayed within one pixel of 50:50 and the center drop kept the group together. The normal workflow also passed acceptance on a Linux workstation. That is not a claim about a particular physical display configuration, mixed DPI, Wayland or every window manager. Native Windows and macOS pane interactions are not verified; see [Compatibility](COMPATIBILITY.md) for separate package coverage.

**OPUS BRAIN DEV**
