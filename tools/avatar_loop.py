#!/usr/bin/env python3
"""Build locked avatar loop from Git-FED supplied cutout only. Never substitute."""
import argparse, subprocess
p = argparse.ArgumentParser()
p.add_argument("cutout", help="transparent avatar cutout PNG supplied by Git-FED")
p.add_argument("output", help="output .mov with alpha")
p.add_argument("--seconds", type=float, default=4.0)
p.add_argument("--height", type=int, default=300, help="height at 1080p, locked 300")
a = p.parse_args()
frames = int(30 * a.seconds)
# fake-flip sway: horizontal scale breathes 1.00 -> 0.82 -> 1.00, loop
vf = (
    f"scale=-1:{a.height}:flags=lanczos,"
    f"pad=iw+40:{a.height + 20}:(ow-iw)/2:(oh-ih)/2:color=black@0,"
    f"scale=w='trunc(iw*(0.91+0.09*cos(2*PI*n/{frames}))/2)*2':h=ih:eval=frame,"
    "format=yuva420p"
)
subprocess.run(
    ["ffmpeg", "-y", "-loop", "1", "-t", str(a.seconds), "-i", a.cutout,
     "-vf", vf, "-r", "30", "-c:v", "qtrle", a.output],
    check=True,
)
print(a.output)
