# Weldcome for macOS · Apple Silicon

[Download the Mac DMG from the latest release](https://github.com/opusbraindeveloper/Weldcome/releases/latest#assets) · **macOS Preview**

This arm64 build targets Apple Silicon on macOS 26 or later. Python 3.9 or later and Apple Command Line Tools are required.

[Installation in ten languages](DOCUMENTATION.md#macos-installation-in-your-language). For 1.0.4, use the copy-first steps below if the DMG’s bundled “Start here” note still says to open the installer in place.

## Install and open Weldcome

1. Install and open [official Welder](https://github.com/weldereffects/welder/releases) separately. Download the **macOS Apple Silicon DMG** from the Weldcome release.
2. Open the DMG in Finder. **Drag `Install Weldcome.app` out of the disk image to your Desktop**, then eject the disk image. Double-click the copy on your Desktop, not the one inside the DMG.
3. If macOS blocks the copied installer because it cannot verify the developer, and you trust the download from the official release, go to **System Settings → Privacy & Security → Open Anyway** and confirm. See [Apple’s instructions](https://support.apple.com/en-us/102445). Keep Gatekeeper enabled.
4. Confirm the detected Welder or use **Browse** to locate the official app. Select the components you want and click **Install**. A valid but unverified Welder version shows a warning and can still be selected.
5. Click **Open Weldcome** to launch the companion, or **Show Weldcome in Finder** to locate it. On later launches, open **Weldcome.app** from your **user Applications** folder: in Finder, press **Shift–Command–G** and enter `~/Applications`. Do not reopen the installer or launch stock Welder to start Weldcome. The original Welder launcher still opens stock Welder.
6. Keep production projects outside the install folder. Start with a synthetic scene or a non-confidential copy.

## If macOS keeps blocking it

The 1.0.4 preview is ad hoc signed, not notarized. Copying the installer out of the DMG before approving it resolved a reported repeated block. It does not notarize the app or guarantee that macOS will allow it. Apple documents that [Gatekeeper can run downloaded apps from a separate read-only location](https://developer.apple.com/documentation/fileprovider/nsfileprovidererror/code/providertranslocated); the exact cause of the repeated prompt was not confirmed.

If the warning still repeats after following the steps above, report whether it names **Install Weldcome** or **Weldcome**, whether you opened the Desktop copy or the installed app, the exact notice, and your macOS version. Do not disable system protections. Keep personal information out of screenshots.

Weldcome installs separately and leaves official Welder untouched. The DMG includes the **Partial Survival Toolkit** (82 gizmos); there is no separate pack to download. Corridor Key model downloads and inference are not included in this Mac package. The Linux host compatibility list does not apply, and Intel Macs are not supported.

The 1.0.4 DMG was built on Apple Silicon. Mounting and the installer signature were checked. The copy-first installation flow was confirmed in a user test; this does not constitute full desktop validation, including [modular workspace panes](WORKSPACE-PANES.md).

If you already downloaded the older ZIP, follow the notes for [1.0.3](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.3). The earlier standalone package has separate [1.0.2 instructions](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.2).

[Source, component notices and hashes](SOURCE-AND-VERIFICATION.md) · [Report an issue](https://github.com/opusbraindeveloper/Weldcome/issues/new)

Maintained by **OPUS BRAIN DEV**.
