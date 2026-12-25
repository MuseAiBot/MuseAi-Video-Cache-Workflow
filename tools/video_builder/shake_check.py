#!/usr/bin/env python3
"""Zoom a frozen still through the same math, measure jitter. usage: shake_check.py SRC POSTER_X POSTER_Y"""
import subprocess as sp, sys
import numpy as np, cv2
from PIL import Image
from hook_zoom import *

src, px, py = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
raw = sp.check_output(["ffmpeg", "-v", "error", "-ss", str(START), "-i", src, "-frames:v", "1",
    "-vf", f"format=gray,scale={MW}:{MH}:flags=lanczos+accurate_rnd",
    "-f", "rawvideo", "-pix_fmt", "gray", "-"])
still = Image.frombytes("L", (MW, MH), raw)

def frame(n):
    x, y, w, h = box(n, px, py)
    return np.array(still.resize((W, H), Image.LANCZOS, box=(x, y, x+w, y+h)))

corners = np.array([[0, 0], [W, 0], [0, H], [W, H]], float)
errs, prev = [], frame(0)
for n in range(1, N):
    cur = frame(n)
    a = cv2.goodFeaturesToTrack(prev, 600, 0.01, 12)
    b, st, _ = cv2.calcOpticalFlowPyrLK(prev, cur, a, None, winSize=(31, 31), maxLevel=3)
    ok = st.ravel() == 1
    M, _ = cv2.estimateAffinePartial2D(a[ok], b[ok], ransacReprojThreshold=0.5)
    x0, y0, w0, _h = box(n-1, px, py)
    x1, y1, w1, _h = box(n, px, py)
    want = (corners * (w0 / W) + [x0 - x1, y0 - y1]) * (W / w1)
    got = corners @ M[:, :2].T + M[:, 2]
    errs.append(np.linalg.norm(got - want, axis=1).max())
    prev = cur
e = np.array(errs)
print(f"pairs {len(e)}  corner error px: rms {np.sqrt((e**2).mean()):.4f}  max {e.max():.4f}")
print("PASS" if e.max() < 0.25 * W / 1920 else "FAIL")
