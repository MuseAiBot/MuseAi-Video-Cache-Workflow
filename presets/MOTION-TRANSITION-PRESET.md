# Motion Transition Preset

- Simple flow. No face zoom, ever.
- Hook black-and-white zoom only, upscale before zoom to kill jiggle.
- Fading transitions audio and video every boundary, 0.4s reference, nothing abrupt.
- Memes plain, no zoom/pan/filter/animation. Cards hard in/out.
- Avatar flip sway only. Lights slow loop. Chat step-motion arrivals.

## Slow push-in Ken Burns zoom

- Black-and-white hook part only. Slow push-in, no face zoom.
- Upscale source 4x before zoompan to kill jiggle, then scale 1920x1080.
- Reference: zoom from 1.00 to 1.12 over hook duration, center crop, 30fps.
- Tool: tools/ken_burns_push_in.py in this repository.
