# Weldcome for Windows x64 · CPU preview

[Find Windows assets in the releases](https://github.com/opusbraindeveloper/Weldcome/releases)

This x64 Setup installs its own Weldcome copy. It does not patch stock Welder. Windows 10/11 x64 is the target. The Linux host compatibility list does not apply. Check the release notes for exact Wine results; native Windows validation is separate.

## Install

1. Download the Windows x64 Setup asset from the single release. Setup is the only file needed for an ordinary install.
2. Run as your regular user and select a new folder for the first test. Keep projects outside that folder.
3. Launch with the Windows shortcut. Use the same Setup to repair or change components.

The preview is not Authenticode-signed. Leave Windows protections enabled. If your system or organization blocks it, report the exact notice. The release checksum manifest is optional for verifying the download; it is not a publisher signature.

## Scope

| Area | Windows preview scope |
| --- | --- |
| Familiar workspace | Numeric fields support caret editing with Up and Down; the wheel is unchanged. Read folders open on one click. For builds with the grouped toolbar, the Viewer keeps channel/display controls, A/B comparison and right-side actions in separate compact groups. Saved filter-edge settings are preserved for supported nodes. |
| Modular workspace panes | See the [Familiar workspace guide](WORKSPACE-PANES.md) for builds that include the new pane controls. Native Windows docking, cross-display movement and layout restoration are not verified. |
| Floating Panels | Included and off by default. Enable from **Weldcome → Floating Panels**. Native Windows positioning, DPI and multiple monitors remain to be tested. |
| Optional tools | 43 Familiar node shortcuts and 82 Partial Survival Toolkit gizmos in the shared catalog. This does not claim each tool has been fully validated on Windows. |
| Media | The 1.0.1 Preview 2 exercised CPU OpenEXR, H.264/HEVC read and ProRes write and reopen in Wine. Check the exact release for retest coverage; H.264/HEVC export is not validated. |
| Not included | Vulkan compute, external OCIO configurations, OpenVDB, Alembic, Corridor Key and its models, RIFE, embedded Python render callbacks and the Linux in-app manager. Windows component maintenance uses Setup. |

## Validation and feedback

Read the release notes for exact tests on the final installer. Useful native tests include install, startup via shortcut, opening a synthetic scene, Floating Panels, repair and uninstall while preserving project files. Record Windows edition/version, CPU/GPU, steps, and the exact error. Use a minimal scene with shareable test media. Do not include production plates, private paths, credentials, or desktop information.

[Source, component notices and hashes](SOURCE-AND-VERIFICATION.md) · [Report an issue](https://github.com/opusbraindeveloper/Weldcome/issues/new)

Maintained by **OPUS BRAIN DEV**.
