# Linux build provenance and verification

Maintained by **OPUS BRAIN DEVELOPER**.

- This package is a Weldcome overlay, not a byte-for-byte copy of the official Welder 0.2.9 distribution.
  The official 0.2.9 Linux x86-64 host is the tested base; its bundled mirror is checked against the pinned archive digest.
- The UI and profile renderer are built from the corresponding v776 source snapshot, reusing unchanged
  objects from the sealed build. They are not the host application's executables. The renderer's internal
  `welder 0.2.4` banner is legacy metadata, not the compatible host version. Both executable digests are in `payload/skin.json`.
- Build configuration: GCC/CMake Release, OpenColorIO 2.5.2, Alembic 1.8.8 and OpenVDB 10;
  native host libraries as described in the source archive. See its `BUILD.md` and `build-private.sh`.
  Building with different toolchains or dependency revisions can change binary bytes.
- Bundled oneTBB: Ubuntu `libtbb12 2021.11.0-2ubuntu2`, source package
  [onetbb](https://launchpad.net/ubuntu/+source/onetbb/2021.11.0-2ubuntu2); Blosc: Ubuntu
  `libblosc1 1.21.5+ds-1build1`, source package
  [c-blosc](https://launchpad.net/ubuntu/+source/c-blosc/1.21.5+ds-1build1).
  Supplied unmodified alongside the OpenVDB runtime. License texts and dependencies are in `avisos/`.
  The Linux executables' relative ELF RPATH resolves these libraries without a system installation.
- The installer code is included in this archive. Corresponding native source, notices and build instructions
  are provided in the separate source asset for the same release. The native source is AGPL-3.0; see its license
  and the component-specific notices.
- Check external hashes from the release before extraction, and run `sha256sum --strict -c SHA256SUMS`
  inside this extracted archive. SHA-256 verifies integrity, not a publisher's identity. Use the private
  repository's release as the trusted download channel; signing status is stated on the release.
- Full first-time model download/inference is distinct from installer validation. This release's installer
  QA validates the verified uv bootstrap and failure/retry behavior; it does not claim an end-to-end CUDA test.

## Windows x64 preview

The [Windows prerelease](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1-win-preview1) uses a separate PE x64 build and Windows installer, not the Linux overlay. See [Windows preview](WINDOWS-PREVIEW.md) for what was tested and what remains pending, and use the Windows release’s own source archive and SHA-256 manifest. The macOS build remains separate and pending.
