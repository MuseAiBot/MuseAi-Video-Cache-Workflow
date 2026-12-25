#!/usr/bin/env python3
"""
Slow push-in Ken Burns zoom, CORRECTED upscaled version (2026-12-25).

This file replaces the incorrect 744-byte cache version that used
zoompan s=1920x1080 (downscaled output, frame center, no vignette,
no audio). Same code as tools/hook_builder_upscaled.py.

The old cache item tools/ken_burns_push_in.py is INCORRECT: it used
zoompan with s=1920x1080, a downscaled output, frame center, no
vignette, no audio. The screen shakes when the zoom is downscaled.

This builder never downscales the proof:
  1. Source segment is converted to 60fps first, so every output frame
     gets its own zoom step (half the step size of 30fps).
  2. Each frame is upscaled BEFORE zooming, per-frame lanczos
     (eval=frame): scale to 3840*zoom x 2160*zoom, zoom 1.00 -> 1.14.
  3. A fixed 3840x2160 crop window is taken at a configurable center
     (default x 0.40, y 0.50, the Black Clover poster), clamped inside
     the scaled frame. Crop position is a float expression evaluated
     per frame, so movement is subpixel, never integer-crop jitter.
  4. Black and white (hue=s=0), dark vignette, 3840x2160 master out.
     NO scale down to 1920 anywhere in this builder.
  5. Hook audio from the source segment is preserved (AAC 192k).
  6. crop-track.json is written next to the output: per-frame zoom,
     scaled size, crop window, and visible source rectangle, so any
     future bot renders the identical zoom from cache.

Cache rule: an upscaled zoom effect is cached as master segment
(3840x2160 mp4) + this builder + HOOK-ZOOM-PRESET.md + crop-track.json
in GitHub. Downscale only at final export, if at all.

Example:
  python3 hook_builder_upscaled.py \
      --source ~/workspace/video-builder-test/source.mp4 \
      --start 76.48 --duration 5.94 \
      --output ~/workspace/video-builder-test/piece2-hook-upscaled-cache/hook-3840-test.mp4
"""
import argparse
import json
import os
import subprocess
import sys

MASTER_W = 3840
MASTER_H = 2160


def crop_track(duration, fps, zoom_end, center_x, center_y):
    frames = int(round(duration * fps))
    track = []
    for i in range(frames):
        t = i / fps
        zoom = 1.0 + (zoom_end - 1.0) * (t / duration if duration else 0)
        scaled_w = MASTER_W * zoom
        scaled_h = MASTER_H * zoom
        crop_x = min(max(center_x * scaled_w - MASTER_W / 2, 0.0),
                     scaled_w - MASTER_W)
        crop_y = min(max(center_y * scaled_h - MASTER_H / 2, 0.0),
                     scaled_h - MASTER_H)
        track.append({
            "frame": i,
            "t": round(t, 6),
            "zoom": round(zoom, 6),
            "scaled_w": round(scaled_w, 3),
            "scaled_h": round(scaled_h, 3),
            "crop_x": round(crop_x, 3),
            "crop_y": round(crop_y, 3),
            "crop_w": MASTER_W,
            "crop_h": MASTER_H,
            "visible_source_fraction_w": round(1.0 / zoom, 6),
            "visible_source_fraction_h": round(1.0 / zoom, 6),
        })
    return track


def build_cmd(source, start, duration, output, zoom_end, fps,
              center_x, center_y, crf):
    # zoom(t) = 1 + (zoom_end - 1) * t / duration
    z = f"(1+{zoom_end - 1:.6f}*t/{duration:.6f})"
    # Crop origin: center point of the scaled frame, clamped in bounds.
    # min/max keep the 3840x2160 window inside the scaled frame at all
    # times; at zoom 1.00 the window is the whole frame (origin 0,0).
    cx = (f"min(max({center_x:.6f}*in_w-{MASTER_W // 2},0),"
          f"in_w-{MASTER_W})")
    cy = (f"min(max({center_y:.6f}*in_h-{MASTER_H // 2},0),"
          f"in_h-{MASTER_H})")
    vf = (
        f"fps={fps},"
        f"scale=w='{MASTER_W}*{z}':h='{MASTER_H}*{z}':eval=frame:flags=lanczos,"
        f"crop={MASTER_W}:{MASTER_H}:x='{cx}':y='{cy}',"
        "hue=s=0,"
        "vignette=angle=PI/5,"
        "format=yuv420p"
    )
    return [
        "ffmpeg", "-y",
        "-ss", f"{start:.3f}", "-i", source,
        "-t", f"{duration:.3f}",
        "-vf", vf,
        "-c:v", "libx264", "-preset", "fast", "-crf", str(crf),
        "-r", str(fps),
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        output,
    ]


def main():
    ap = argparse.ArgumentParser(
        description="Upscaled black-and-white hook builder, 3840x2160 master, never downscaled")
    ap.add_argument("--source", required=True)
    ap.add_argument("--start", type=float, required=True)
    ap.add_argument("--duration", type=float, default=5.94)
    ap.add_argument("--output", required=True)
    ap.add_argument("--zoom-end", type=float, default=1.14)
    ap.add_argument("--fps", type=int, default=60)
    ap.add_argument("--center-x", type=float, default=0.40,
                    help="Zoom center x fraction (default 0.40, Black Clover poster)")
    ap.add_argument("--center-y", type=float, default=0.50)
    ap.add_argument("--crf", type=int, default=16)
    args = ap.parse_args()

    cmd = build_cmd(args.source, args.start, args.duration, args.output,
                    args.zoom_end, args.fps, args.center_x, args.center_y,
                    args.crf)
    print("Running:", " ".join(cmd), flush=True)
    result = subprocess.run(cmd)
    if result.returncode != 0:
        return result.returncode

    track = crop_track(args.duration, args.fps, args.zoom_end,
                       args.center_x, args.center_y)
    track_path = os.path.join(os.path.dirname(os.path.abspath(args.output)),
                              "crop-track.json")
    with open(track_path, "w") as f:
        json.dump({
            "master_w": MASTER_W, "master_h": MASTER_H,
            "fps": args.fps, "duration": args.duration,
            "start": args.start, "zoom_start": 1.0,
            "zoom_end": args.zoom_end,
            "center_x": args.center_x, "center_y": args.center_y,
            "frames": track,
        }, f, indent=1)
    print(f"Wrote {track_path} ({len(track)} frames)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
