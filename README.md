![Weldcome](Weldcome.png)

# Weldcome · Familiar workflows for Welder

Weldcome adds a Familiar workspace to Welder and puts skins, compositing tools, and optional components in a single manager. It is not a claim of full feature parity.

[**Project portal**](PROJECT-PORTAL.md) · [**Download Linux 1.0.1-rc4**](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1-rc4) · [**Windows x64 preview**](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1-win-preview1) · [**Report a problem**](https://github.com/opusbraindeveloper/Weldcome/issues/new)

[English](PROJECT-PORTAL.md#en) · [Español](PROJECT-PORTAL.md#es) · [Français](PROJECT-PORTAL.md#fr) · [Deutsch](PROJECT-PORTAL.md#de) · [Italiano](PROJECT-PORTAL.md#it) · [Português](PROJECT-PORTAL.md#pt) · [Русский](PROJECT-PORTAL.md#ru) · [简体中文](PROJECT-PORTAL.md#zh) · [日本語](PROJECT-PORTAL.md#ja) · [한국어](PROJECT-PORTAL.md#ko)

| Component | Status |
| --- | --- |
| Linux x86-64 | Verified with the official Welder 0.2.9 distribution |
| Windows 10/11 x64 | [Standalone CPU preview](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1-win-preview1). Wine smoke tests only; native Windows validation pending. |
| macOS | Updated native build pending. No macOS installer in these releases. |
| Familiar skin | Floating Panels included, off by default. Enable from **Weldcome → Floating Panels**. |
| Familiar tools | 43 shortcuts in 1.0.1-rc4; 8 in the original 1.0.0; not an engine port count |
| Partial Survival Toolkit | 82 of 292 installable, including entries needing follow-up; 210 not included, not 210 missing engine nodes |
| Corridor Key | Verified uv bootstrap and model-only retry. Allow about 13 GB plus temporary space. Full download and CUDA inference were not repeated. |

| Clean installation | Components detected |
| --- | --- |
| ![Clean installer](clean-en.png) | ![Detected components](installed-es.png) |

**Linux: start on a clean copy.** Download and extract the Linux ZIP, then run `install.sh`. No separate checksum download is required to install. Pick the Welder folder and the components you want. [Release notes and updated guides](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1-rc4)

**Windows preview:** download Setup from the private release and run it as your regular user. It installs its own copy of Weldcome; it does not patch stock Welder. [Windows installation, capabilities and known gaps](WINDOWS-PREVIEW.md).

**Contributions welcome.** Pick an open case from the portal, then share a minimal scene, a focused patch, or an installation report. This repo is private during testing. The repository and distributed components have their own applicable terms and third-party notices. [Repository license](LICENSE) · [Component notices and corresponding source](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1-rc4)

**Linux RC4:** bundled oneTBB/Blosc, actionable CLI and GTK errors, and a model-only retry. Includes the existing folder chooser and explicit opt-in for other Welder versions.

**OPUS BRAIN DEVELOPER**

[Historical RC1 source changes and packaging metadata](Weldcome-1.0.1-rc1-source.patch) · apply to the unpacked **1.0.0 installer source** with `patch -p1`, then verify `SHA256SUMS`. The original 1.0.0 release remains available.

## Familiar changes in RC4

- Up and Down adjust the decimal place at the text cursor; the mouse wheel remains available.
- New Blur, Sharpen, Defocus, EdgeBlur and Dilate nodes extend image edges. Crop → Black Outside stays black; existing nodes retain their saved behavior.
- The Viewer uses more toolbar width without changing framing. In Read, one click enters a folder; one click on a file selects it.
- Linux RC4 and the Windows preview share the v776 changes, but their installers and validation are separate.

[Build provenance and validation notes](SOURCE-AND-VERIFICATION.md)
