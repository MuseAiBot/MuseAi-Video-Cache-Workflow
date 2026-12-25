#!/usr/bin/env python3
"""Slow push-in Ken Burns zoom for black-and-white hook. No face zoom.
Usage: ken_burns_push_in.py input.mp4 output.mp4 [seconds]
Upscales 4x before zoompan to kill jiggle, grayscale, center push 1.00->1.12.
"""
import subprocess, sys
src, out = sys.argv[1], sys.argv[2]
dur = float(sys.argv[3]) if len(sys.argv) > 3 else 10.0
frames = int(dur * 30)
vf = (f"trim=0:{dur},setpts=PTS-STARTPTS,scale=7680:4320,"
      f"zoompan=z='1+0.12*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=30,"
      f"hue=s=0,format=yuv420p")
subprocess.run(['ffmpeg','-y','-v','error','-i',src,'-vf',vf,'-r','30',
                '-c:v','libx264','-preset','veryfast','-crf','20','-an',out], check=True)
print(out)
