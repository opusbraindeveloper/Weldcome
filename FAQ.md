# Questions and troubleshooting

### Which download do I need?

Pick the installer or archive for your platform on [the 1.0.1 release](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1). Source archives are for development. `SHA256SUMS` is an optional integrity check, not a publisher signature.

### The Linux installer will not accept my folder. What now?

Choose the actual Welder folder, not the installer directory or a parent disk. For a first check, use a writable local folder and the tested Welder 0.2.9 host offered by the manager. For an external drive, check that the mount and permissions support the operations the installer reports. A version warning is not evidence that an untested build will work. Preserve a stock copy and use a disposable target to test. Include the exact error code/detail if it still fails.

### Did a failed Corridor Key model download undo the other components?

Not necessarily. The manager reports what installed and can retry models separately. Read its diagnostics, confirm the destination has enough space, and consent to model downloads only if you want them. Keep logs private unless reviewed and redacted. Models are shared separately from the skin; check whether other installations need them before removing a cache.

### Why isn't Floating Panels active after install?

It is included with Familiar, but off by default. Toggle it under **Weldcome → Floating Panels**. If an old window position is off-screen, use **Reset Floating Panel Positions** from that menu. If the behavior depends on your window manager, DPI, or monitors, include those details in the report.

### A node is listed but its settings or output differ.

An installed shortcut, a native counterpart and a format import mapping are different things. Check the [coverage inventory](PROJECT-PORTAL.md#familiar-inventory) and the [platform scope](SOURCE-AND-VERIFICATION.md). Supply a minimal synthetic scene and say whether the problem happens on creation, render, reopening or exchange. A matching name is not a promise of full parity.

### Why do new filters behave differently at the image boundary?

New supported filters can extend edge pixels. **Crop → Black Outside** still supplies explicit black. Existing nodes without the new metadata keep their prior behavior. The [filter and editor notes](FAMILIAR-EDGE-AND-EDITOR-UPDATE.md) give the details.

### Can I use the Windows and Mac builds for production?

Test your own workflow first. Windows is an unsigned CPU preview, tested in Wine, and the [preview guide](WINDOWS-PREVIEW.md) lists its feature limits. The [Mac package](MACOS.md) is Apple Silicon only and is ad hoc signed, not notarized. Neither label promises every node, codec, device and driver combination.

[Getting started](GETTING-STARTED.md) · [Contributing](CONTRIBUTING.md)
