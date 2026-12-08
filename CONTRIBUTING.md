# Contributing to Weldcome

Artists, testers and developers are welcome. A good first contribution is a small, reproducible report for a node or a platform workflow you already use.

## Before opening an issue

Check [what ships](PROJECT-PORTAL.md), your platform's [scope](SOURCE-AND-VERIFICATION.md), and [existing issues](https://github.com/opusbraindeveloper/Weldcome/issues). Use a synthetic scene or redistributable test asset.

Include:

1. Exact release asset, OS/version and architecture. Add driver, display server, monitor scaling or codec only if relevant.
2. Exact steps from a blank or minimal scene. Attach it only if its media and paths are safe to share.
3. Expected and actual behavior, with the exact error where useful. Say whether the problem is install, controls, render, save/reopen, exchange, repair or rollback.
4. A public-safe capture if it explains the problem. Remove names, home directories, desktop notifications, licensed plates and unrelated windows. Never attach credentials, unreviewed debug archives or production files.

## Contribute a skin, node or gizmo

- Start from the **matching source archive** for your target platform, not the web page's automatically generated source ZIP. The [verification guide](SOURCE-AND-VERIFICATION.md) explains the distinction.
- Keep a new tool or fix small and isolated. Document its name, dependencies, license, platform scope and known failures. Do not copy proprietary assets or omit component-specific notices.
- For a port, show controls, render, save and reopen from a disposable install. For exchange claims, test reopening in a new process. Add CPU and GPU evidence separately if both are claimed, and check optional install and repair if packaging changes.
- Open an issue describing the proposal before a large catalog or installer change. Include the exact source baseline and a minimal patch, plus a short test matrix. Do not report untested behavior as verified.

Useful work: native Windows preview validation, accessibility and display behavior on Mac, and Survival Toolkit entries marked outside the installer catalog. See [the project portal](PROJECT-PORTAL.md) for individual rows and exclusions.

[Security reporting](SECURITY.md) · [License](LICENSE) · [Documentation](DOCUMENTATION.md)
