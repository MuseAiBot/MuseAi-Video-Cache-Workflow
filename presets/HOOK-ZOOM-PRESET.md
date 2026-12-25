# Hook Zoom Preset (upscaled master, cache correction)

Git-FED 2026-12-25 2:12-2:13 PM EST: the screen shakes when it is downscaled. Upscale the zoom effect. The one in cache was incorrect.

## Incorrect cache item, do not use as it was

- Old `tools/ken_burns_push_in.py` (744 bytes) used zoompan with `s=1920x1080`: downscaled output, frame center, no vignette, no audio. That is the downgraded version.
- Old preset lines said upscale 4x before zoompan, then scale 1920x1080. The downscale-to-1920 step is incorrect and causes the shaking.
- Correction: `tools/ken_burns_push_in.py` is replaced with the correct upscaled builder, same code as `tools/hook_builder_upscaled.py`. Presets `presets/HOOK-PRESET.md` and `presets/MOTION-TRANSITION-PRESET.md` carry correction sections removing the downscale step.

## Correct numbers

- Master output: 3840x2160. Never downscale the hook proof to 1920x1080.
- Frame rate: 60fps, so each zoom step is half the size of a 30fps step.
- Upscale before zoom, per frame, lanczos: scale to 3840 x zoom by 2160 x zoom, zoom 1.00 to 1.14 over the hook duration.
- Crop window: fixed 3840x2160, float subpixel origin evaluated per frame, configurable center, default center x 0.40, y 0.50 (Black Clover poster), clamped inside the scaled frame.
- Black and white: hue=s=0. Dark vignette: angle PI/5.
- Hook audio preserved from the source segment, AAC 192k. No silence over 2 seconds.
- Hook segment example, Episode 1 Black Clover: source start 76.48s, duration 5.94s, transcript line [00:01:16.48-00:01:22.42] "but it was halted from transforming into its perfect form." Full line lands, "form" not cut.
- Encoder: libx264, preset fast, crf 16, yuv420p, faststart.

## How upscaled zoom effects are cached

An upscaled zoom effect is cached in GitHub as 4 pieces together:

1. Master segment: the finished hook at 3840x2160 mp4, upscaled, never downscaled.
2. Builder: `tools/hook_builder_upscaled.py` (and the corrected `tools/ken_burns_push_in.py`, same code).
3. Preset: this file, `presets/HOOK-ZOOM-PRESET.md`, exact numbers.
4. Crop track: `crop-track.json`, per-frame zoom, scaled size, crop window, visible source fraction, so any future bot renders the identical zoom.

Downscale only at final export, if at all. Never throw away the upscaled master and cache or show only a 1920 downscale. What is not cached: individual 7680x4320 frames, gigabytes for one hook, helps nobody.

## Builder command

python3 tools/hook_builder_upscaled.py --source source.mp4 --start 76.48 --duration 5.94 --output hook-3840-test.mp4

Options: --zoom-end (default 1.14), --fps (default 60), --center-x (default 0.40), --center-y (default 0.50), --crf (default 16). Writes crop-track.json next to the output.
