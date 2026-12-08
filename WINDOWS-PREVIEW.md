# Weldcome for Windows x64 · preview 1

This standalone CPU preview uses the same Familiar v776 changes as Linux RC4.
It does not patch the official Welder installation. Windows 10/11 x64 is the
target; this candidate has not yet been validated on native Windows.

## Install

1. Download **Weldcome-Setup-1.0.1-win-preview1-x64.exe** from the [private
   release](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1-win-preview1).
   It is the only file needed for an ordinary install.
2. Run Setup as your regular user. Use a new folder for the first test rather
   than an existing Welder folder. Select the add-ons you want.
3. Launch through its Windows shortcut. Keep project files outside the program
   folder. Use the same Setup to repair or change components.

SHA256SUMS is optional for verifying the download, not a publisher signature.
The preview is not Authenticode-signed. Do not turn off Windows protections to
run it; if your system or organization blocks it, report the exact notice.

## Included and pending

| Area | Windows preview scope |
| --- | --- |
| Familiar workspace | Includes the v776 numeric caret controls, with the mouse wheel retained; Read folder navigation; adaptable Viewer toolbar; and edge extension for newly created filters. Existing saved nodes are not retuned. |
| Floating Panels | Included and off by default. Enable from **Weldcome → Floating Panels**. Native Windows positioning, DPI and multiple monitors remain to be tested. |
| Optional tools | 43 Familiar node shortcuts and 82 Partial Survival Toolkit gizmos from the RC4 catalog. These counts describe the installable files, not a claim that each tool has been fully validated on Windows. |
| Media | CPU OpenEXR, H.264 and HEVC reading, and ProRes writing and reopening. H.264/HEVC export is not validated. |
| Not included | Vulkan compute, external OCIO configurations, OpenVDB, Alembic, Corridor Key and its model setup, RIFE, and embedded Python render callbacks. Installer Python is separate. The Linux in-app manager is not part of this Windows preview; component maintenance uses Setup. |

## Validation and feedback

Read the Windows release notes for exact tests on the final installer. Wine can
catch installation and packaging regressions; it does not establish support on
a native Windows system, physical GPU behavior or SmartScreen reputation.

The most helpful first report is whether Setup, the shortcut, a simple project
and Floating Panels work on your machine, and whether repair and uninstall
preserve your projects. Include Windows edition/version, CPU/GPU, the exact
error and a small non-confidential reproduction. Do not attach private paths,
credentials or production plates.

Corresponding source and component notices are in the source ZIP next to the
installer. Linux RC4 remains the reference build. The updated native macOS
build is pending and is not included here.

**OPUS BRAIN DEVELOPER**
