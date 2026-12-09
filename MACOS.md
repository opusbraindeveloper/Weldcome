# Weldcome for macOS · Apple Silicon

[Weldcome 1.0.3 release](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.3) · **macOS Preview**

This arm64 build targets Apple Silicon on macOS 26 or later. Python 3.9 or later and Apple Command Line Tools are required. The installer package’s own instructions take precedence for installing, repairing or removing it.

1. Install [official Welder](https://github.com/weldereffects/welder/releases) separately. Choose the **macOS arm64** archive from the Weldcome release and extract the complete archive.
2. Keep `Weldcome.app` and `manager/` together. Open `manager/Weldcome Manager.app`, use the detected Welder or browse to your official Welder.app, then select optional components and install. An unverified host shows a warning.
3. Reopen the manager and choose **Open Weldcome**. Confirm that the candidate shown in the manager matches the asset’s release notes. If you upgraded and kept the previous version, **Rollback** can switch back.
4. Keep production projects outside the install folder. Start with a synthetic scene or a non-confidential copy.

The build is ad hoc signed, not notarized. Keep Gatekeeper and other protections enabled. If it is blocked, report the exact notice and macOS version rather than disabling safeguards.

The 1.0.3 add-on opens separately and leaves official Welder untouched. The Linux host compatibility list does not apply. For the earlier standalone package, use the [Weldcome 1.0.2 release](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.2) instructions. See the asset’s release notes for its native test status; native smoke results reported for the 1.0.1 v776 package do not carry over to another build. Native macOS testing of the [modular workspace panes](WORKSPACE-PANES.md) is not verified. No Intel support or validated GPU/model workflow is included. Report any issue with the release asset name, Mac model, macOS version, relevant steps, and expected versus actual output. Use test media only and keep personal information out of screenshots.

[Source, component notices and hashes](SOURCE-AND-VERIFICATION.md) · [Report an issue](https://github.com/opusbraindeveloper/Weldcome/issues/new)

Maintained by **OPUS BRAIN DEV**.
