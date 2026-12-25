#!/usr/bin/env python3
"""BW hook with float crop zoom. usage: hook_zoom.py SRC OUT POSTER_X POSTER_Y"""
import json, subprocess as sp, sys
from PIL import Image

START, END, FPS = 76.48, 82.42, 60
SW, SH = 1920, 1080          # source
MW, MH = 3840, 2160              # master
W, H = MW, MH                    # hook stays 4K, downscaled only at final
Z1 = 1.14
N = round((END - START) * FPS)   # 356
VIG = "vignette=angle=PI/5"

def clamp(v, lo, hi):
    return max(lo, min(hi, v))

def box(n, px, py):
    """float crop on master for output frame n; px py = poster centre in source pixels"""
    p = n / (N - 1)
    e = p * p * (3 - 2 * p)                      # smoothstep
    z = 1 + (Z1 - 1) * e
    ax = clamp(MW/2 + (px*MW/SW - MW/2) / (1 - 1/Z1), 0, MW)
    ay = clamp(MH/2 + (py*MH/SH - MH/2) / (1 - 1/Z1), 0, MH)
    w, h = MW / z, MH / z
    x, y = ax * (1 - 1/z), ay * (1 - 1/z)        # always inside frame
    return x, y, w, h

def render(src, out, px, py):
    dec = sp.Popen(["ffmpeg", "-v", "error", "-ss", str(START), "-i", src,
        "-frames:v", str(N), "-an",
        "-vf", f"format=gray,scale={MW}:{MH}:flags=lanczos+accurate_rnd",
        "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=sp.PIPE)
    enc = sp.Popen(["ffmpeg", "-v", "error", "-y",
        "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-ss", str(START), "-t", f"{N/FPS:.6f}", "-i", src,
        "-map", "0:v", "-map", "1:a?",
        "-vf", f"{VIG},format=yuv420p",
        "-c:v", "libx264", "-preset", "slow", "-crf", "16",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart", out], stdin=sp.PIPE)
    n = 0
    while n < N:
        raw = dec.stdout.read(MW * MH)
        if len(raw) < MW * MH:
            break
        x, y, w, h = box(n, px, py)
        frame = Image.frombuffer("L", (MW, MH), raw, "raw", "L", 0, 1)
        enc.stdin.write(frame.resize((W, H), Image.LANCZOS, box=(x, y, x+w, y+h)).tobytes())
        n += 1
    enc.stdin.close()
    dec.stdout.close()
    if dec.wait() or enc.wait() or n != N:
        sys.exit(f"FAIL: {n}/{N} frames")

def proof(out):
    r = json.loads(sp.check_output(["ffprobe", "-v", "error", "-count_frames",
        "-select_streams", "v:0", "-show_entries",
        "stream=width,height,r_frame_rate,nb_read_frames:format=duration,size",
        "-of", "json", out]))
    print(r["streams"][0], r["format"])
    for n in (0, N//2, N-1):
        sp.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", f"select=eq(n\\,{n})",
                "-frames:v", "1", f"{out}.f{n:03d}.png"], check=True)

if __name__ == "__main__":
    src, out, px, py = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
    render(src, out, px, py)
    proof(out)
