# Familiar workflow update

- In an active Familiar numeric field, Up/Down nudges the digit at the caret. Arrow keys elsewhere are unaffected. The mouse wheel still uses the previous behavior.
- New Blur, Sharpen, Defocus, EdgeBlur and Dilate nodes retain edge pixels at the frame boundary. Existing project nodes without the new property retain their previous rendering. This isn't an operation that replaces black with color: transparent in-frame data stays transparent and Crop with Black Outside still contributes real black to downstream filters.
- The Viewer allocates spare toolbar width to exposure, gamma and saturation rulers. This does not resize the image.
- In the Read browser a single click enters a directory. A single click on a media file still selects it; double-click or Open loads it.

Apply the source commit to the received RC3 native source and rebuild using the current platform toolchain. This patch is source-only and must not overwrite independently developed platform files. The Linux proof does not certify macOS. On Mac verify the four interactions on a native build, with a large display and a narrow Viewer, and keep the prior app available for rollback.
