# Source, licenses and verification

**[Latest release · installers, matching source archives and SHA256SUMS](https://github.com/opusbraindeveloper/Weldcome/releases/latest)**

Weldcome packages differ by platform. Use the source and build instructions identified for the exact asset you downloaded. A matching SHA-256 checksum verifies the bytes, not a publisher's identity. It is not a substitute for OS signature checks or trusted distribution.

| Build | Source and installation model | Validation boundary |
| --- | --- | --- |
| Linux x86-64 | GCC/CMake Release; Overlay for the [exact verified Linux Welder builds](COMPATIBILITY.md). Follow the source archive's `BUILD.md`. The UI and renderer are not the stock host executables. | Linux installer workflow tested; this does not certify fresh optional model downloads or CUDA inference. |
| macOS 26+ · Apple Silicon | arm64 native package; see the matching source and Mac build directions. Requires Python 3.9 or later and Apple Command Line Tools. Ad hoc signing only; not notarized. | Consult the release notes for native validation of the exact macOS asset. No Intel build or coverage claim for GPU acceleration and model workflows. |
| Windows 10/11 x64 · CPU preview | Standalone Windows PE x64 build and Setup. No stock Welder patch. See the matching Windows source and [preview guide](WINDOWS-PREVIEW.md). | Check the release notes for exact Wine results. Native installation, drivers, desktop integration and SmartScreen reputation require separate Windows verification. |

## Verify a download

Download `SHA256SUMS` from the same release. Compare the digest for the exact filename, using the command for your platform:

```bash
sha256sum 'downloaded-file'       # Linux
shasum -a 256 'downloaded-file'  # macOS
```

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath 'downloaded-file'
```

Only compare against the matching artifact line. If the digest differs, stop and redownload from the release. On Linux the renderer's older internal version banner is legacy metadata, not the tested Welder host version.

## Licenses and reproducibility

Read the repository [license](LICENSE), native source license and the component notices included with each package. Native Welder source is distributed under AGPL-3.0; see the matching source archive and component-specific notices. Keep third-party attributions with redistributed work.

Linux packages include runtime oneTBB and Blosc libraries. Consult the supplied notices for package revisions, sources and dependencies. Windows media components and macOS package dependencies have their own notices. Use the platform build instructions and record the toolchain and dependency revisions for reproducibility; independent builds may differ byte-for-byte.

## Compatibility scope

The [compatibility matrix](COMPATIBILITY.md) documents the 20 stock Linux hosts tested and distinguishes selectable Linux modes from standalone macOS and Windows packages. Verify the exact asset against the release notes.

Supported filter nodes preserve their stored edge extension policy in `.nk` exchange. Explicit black remains image data and existing nodes without this setting are not retuned. This is coverage for the supported edge-policy cases, not a guarantee of full scene, control or pixel parity across file formats and platforms.

Maintained by **OPUS BRAIN DEV**.
