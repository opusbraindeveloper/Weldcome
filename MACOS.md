# Weldcome for macOS · Apple Silicon

[Download from Weldcome 1.0.1](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1)

This arm64 build targets Apple Silicon on macOS 26 or later. Python 3.9 or later and Apple Command Line Tools are required. The installer package’s own instructions take precedence for installing, repairing or removing it.

1. Choose the **macOS arm64** archive on the release page and extract the complete archive.
2. Keep `Weldcome.app` and `manager/` together. Open `manager/Weldcome Manager.app`, choose **Install supplied candidate**, then select your optional components.
3. Reopen the manager and choose **Open Weldcome**. About should show **v776**. If you upgraded and kept the previous version, **Rollback** can switch back.
4. Keep production projects outside the install folder. Start with a synthetic scene or a non-confidential copy.

The build is ad hoc signed, not notarized. Keep Gatekeeper and other protections enabled. If it is blocked, report the exact notice and macOS version rather than disabling safeguards.

Native testing has been reported for this build. No Intel support or validated GPU/model workflow is included. Report any issue with the release asset name, Mac model, macOS version, relevant steps, and expected versus actual output. Use test media only and keep personal information out of screenshots.

[Source, component notices and hashes](SOURCE-AND-VERIFICATION.md) · [Report an issue](https://github.com/opusbraindeveloper/Weldcome/issues/new)

Maintained by **OPUS BRAIN DEV**.
