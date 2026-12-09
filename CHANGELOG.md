# Changelog

## 1.0.2

- **Familiar workspace:** modular panels can be moved individually or as groups, attached in the center of another pane or split at any edge with a visible docking preview. Right-click the tab strip for pane controls, then save named workspaces and choose a startup layout. Per-node Floating Panels remain independent and off by default. [Guide and platform test scope](WORKSPACE-PANES.md).
- **Viewer:** the Familiar toolbar keeps three compact blocks; the spaces between them adjust with the Viewer width.
- **Linux:** 20 exact official x86-64 Welder host packages in the [compatibility matrix](COMPATIBILITY.md). Opening Original from Familiar no longer inherits managed gizmo paths or other Weldcome launch settings. Studio no longer inherits the managed Familiar/Toolkit paths either.
- **Platform scope:** Linux is the overlay. macOS and Windows are standalone; consult the release notes for build-specific checks and limits. Model downloads and GPU behavior are not certified by the Linux installer matrix.

## 1.0.1 · Unified release

[Release notes and all downloads](https://github.com/opusbraindeveloper/Weldcome/releases/tag/v1.0.1)

- **Familiar workspace:** optional Floating Panels, digits adjusted at the caret with arrow keys while retaining wheel input, single-click folder navigation in Read, and more room for Viewer controls.
- **Filtering:** supported newly created nodes extend edge pixels; explicit Crop with Black Outside is preserved. Supported file exchange preserves existing edge-policy metadata without multiplying its hidden control across exports.
- **Linux:** installer includes oneTBB and Blosc runtime dependencies, better diagnostics, verified isolated bootstrap and a separate model retry path. Clean install, repair, upgrade and rollback exercised; full model download and CUDA inference were not repeated.
- **macOS:** Apple Silicon v776 package with native test evidence from the Mac build. No Intel support claim.
- **Windows:** standalone x64 CPU Preview 2. Setup and CPU rendering tested in Wine; native Windows, some codecs and GPU support are not validated.
- **Documentation:** original Weldcome branding, real Linux screenshots from synthetic scenes, localized project catalog, platform guides, and separate source and verification instructions.

For older builds, see [GitHub releases](https://github.com/opusbraindeveloper/Weldcome/releases). Coverage, validation and known limits live in the [project portal](PROJECT-PORTAL.md).
