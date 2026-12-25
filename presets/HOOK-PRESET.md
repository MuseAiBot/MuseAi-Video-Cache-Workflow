# Hook Preset
Black-and-white, smooth slow push-in, 7680x4320 upscale before zoompan, zoom 1.00 to 1.14 over 5 seconds, vignette, main point or best part marked in transcript, no face zooming, no shake.

## Correction (Git-FED 2026-12-25 2:12-2:13 PM EST)

The line above is superseded where it conflicts with this correction. The screen shakes when the zoom is downscaled. Upscale the zoom effect; the one in cache was incorrect.

- No zoompan downscaled output. No scale down to 1920x1080 in the hook piece. The downscale-to-1920 step is removed.
- Correct master: 3840x2160 upscaled segment cached in GitHub, 60fps, per-frame lanczos upscale before zoom to 3840 x zoom by 2160 x zoom, zoom 1.00 to 1.14, fixed 3840x2160 float subpixel crop, configurable center default x 0.40 y 0.50, black and white, vignette angle PI/5, hook audio preserved.
- Cache the upscaled zoom effect as master segment + builder (tools/hook_builder_upscaled.py, corrected tools/ken_burns_push_in.py) + preset (presets/HOOK-ZOOM-PRESET.md) + crop-track.json.
- Downscale only at final export, if at all. Never cache or show only a 1920 downscale as proof.
