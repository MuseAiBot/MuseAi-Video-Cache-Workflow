#!/usr/bin/env python3
"""Build locked avatar loop from Git-FED supplied cutout only. Never substitute."""
import argparse, subprocess, pathlib
p=argparse.ArgumentParser()
p.add_argument("cutout",help="transparent avatar cutout PNG supplied by Git-FED")
p.add_argument("output",help="output .mov with alpha")
p.add_argument("--seconds",type=float,default=4.0)
p.add_argument("--height",type=int,default=300,help="height at 1080p, locked 300")
a=p.parse_args()
# fake-flip sway: horizontal scale breathes 1.00 -> 0.82 -> 1.00, slight sway, loop
vf=(f"scale=-1:{a.height}:flags=lanczos,"
    f"scale=w='iw*(0.91+0.09*cos(2*PI*t/{a.seconds}))':h=ih:eval=frame,"
    f"pad=iw+40:ih+20:(ow-iw)/2+10*sin(2*PI*t/{a.seconds}):(oh-ih)/2:color=black@0,"
    "format=yuva420p")
subprocess.run(["ffmpeg","-y","-loop","1","-t",str(a.seconds),"-i",a.cutout,
                "-vf",vf,"-r","30","-c:v","qtrle",a.output],check=True)
print(a.output)
