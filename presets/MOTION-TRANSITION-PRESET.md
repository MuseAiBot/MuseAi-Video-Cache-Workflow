# Motion Transition Preset

- Simple flow. No face zoom, ever.
- Hook black-and-white zoom only, upscale before zoom to kill jiggle.
- Fading transitions audio and video every boundary, 0.4s reference, nothing abrupt.
- Memes plain, no zoom/pan/filter/animation. Cards hard in/out.
- Avatar flip sway only. Lights slow loop. Chat step-motion arrivals.

## Slow push-in Ken Burns zoom

- Black-and-white hook part only. Slow push-in, no face zoom.
- Upscale before zoom to kill jiggle, keep the 3840x2160 upscaled master. No downscale to 1920x1080 in the hook piece.
- Reference: zoom from 1.00 to 1.14 over hook duration, configurable center default x 0.40 y 0.50, 60fps.
- Tool: tools/hook_builder_upscaled.py in this repository. tools/ken_burns_push_in.py is corrected to the same upscaled builder.

## Correction (Git-FED 2026-12-25 2:12-2:13 PM EST)

The old line "Upscale source 4x before zoompan to kill jiggle, then scale 1920x1080" and the old reference "zoom from 1.00 to 1.12, center crop, 30fps" are removed and superseded by the section above. The screen shakes when it is downscaled; the downscale step in cache was incorrect and caused the shaking.

- Cache the upscaled zoom effect as 3840x2160 master segment + builder + preset (presets/HOOK-ZOOM-PRESET.md) + crop-track.json in GitHub.
- Downscale only at final export, if at all.
