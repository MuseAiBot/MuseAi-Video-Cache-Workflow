#!/usr/bin/env python3
"""Piece 1: upscaled black-and-white zoom hook. Master 3840x2160 60fps, never 1920."""
import json, subprocess, csv, os
HERE=os.path.dirname(os.path.abspath(__file__))
SRC="/home/hatch/workspace/transcripts/2026-12-23-17-28-21/source.mp4"
START,END=76.48,82.42; DUR=END-START
PRESET={"piece":1,"name":"upscaled-bw-zoom-hook","source":SRC,"source_name":"2026-12-23 17-28-21.mp4",
"start":START,"end":END,"duration":DUR,"master":[3840,2160],"fps":60,"zoom":[1.00,1.14],
"zoom_ease":"smoothstep","poster_center_norm":[0.404,0.324],"black_and_white":True,"vignette":True,
"subtitles":"none","audio":"hook audio kept, no loudnorm"}
json.dump(PRESET,open(f"{HERE}/preset.json","w"),indent=2)
# crop track
with open(f"{HERE}/crop-track.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["frame","t","zoom","crop_w","crop_h","crop_x","crop_y","center_x","center_y"])
    for i in range(int(DUR*60)+1):
        t=i/60; p=min(t/DUR,1); e=p*p*(3-2*p); z=1+0.14*e
        cw,ch=3840/z,2160/z; cx=1920+(1684-1920)*e; cy=1080+(947-1080)*e
        w.writerow([i,round(t,4),round(z,6),round(cw,2),round(ch,2),round(cx-cw/2,2),round(cy-ch/2,2),round(cx,2),round(cy,2)])
# ffmpeg filter: upscale first, eased crop zoom in 3840 space, back to 3840, bw, vignette, NO subtitles (Git-FED 2026-12-25)
e=f"(min(t/{DUR},1)*min(t/{DUR},1)*(3-2*min(t/{DUR},1)))"
z=f"(1+0.14*{e})"; cx=f"(1920-236*{e})"; cy=f"(1080-133*{e})"
vf=(f"fps=60,scale=3840:2160:flags=lanczos,"
    f"crop=w='3840/{z}':h='2160/{z}':x='{cx}-3840/{z}/2':y='{cy}-2160/{z}/2':exact=1,"
    f"scale=3840:2160:flags=lanczos,hue=s=0,vignette=angle=0.55,format=yuv420p")
cmd=["ffmpeg","-y","-ss",str(START),"-i",SRC,"-t",str(DUR),"-vf",vf,
     "-c:v","libx264","-preset","medium","-crf","16","-r","60",
     "-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",
     f"{HERE}/piece1-hook-master-3840x2160.mp4"]
print(" ".join(cmd)); subprocess.run(cmd,check=True)
