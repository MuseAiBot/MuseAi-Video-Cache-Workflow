import numpy as np, subprocess, math, pathlib, hashlib, json
W,H,FPS,SEC=1920,1080,30,10
rng=np.random.default_rng(11)
# snow particles wrap vertically over loop
N=260
sx=rng.uniform(0,W,N); sy=rng.uniform(0,H,N); sr=rng.uniform(1.2,3.6,N)
speed=rng.uniform(18,55,N); sway=rng.uniform(4,18,N); phase=rng.uniform(0,6.28,N)
# string lights: 3 sagging rows
bulbs=[]
colors=[(255,209,102),(255,107,107),(120,220,255),(160,255,170),(255,170,240)]
for row,(y0,sag) in enumerate([(30,90),(10,140),(55,70)]):
    for i in range(26):
        x=(i+0.5)*W/26
        y=y0+sag*math.sin(math.pi*((i%6)/6)) if False else y0+sag*(1-abs((x%(W/4))/(W/8)-1))*0.6
        bulbs.append((x,y,colors[(i+row)%len(colors)],rng.uniform(0,6.28)))
proc=subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgba","-s",f"{W}x{H}","-r",str(FPS),
 "-i","-","-c:v","libvpx-vp9","-pix_fmt","yuva420p","-b:v","0","-crf","28","-auto-alt-ref","0",
 "/tmp/vcache/stage/lights/lights-snow-loop.webm"],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
from PIL import Image,ImageDraw
preview=None
for f in range(FPS*SEC):
    t=f/FPS
    im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im,"RGBA")
    # wires
    for row,(y0,sag) in enumerate([(30,90),(10,140),(55,70)]):
        pts=[]
        for x in range(0,W+1,32):
            y=y0+sag*(1-abs((x%(W/4))/(W/8)-1))*0.6
            pts.append((x,y-14))
        d.line(pts,fill=(20,20,20,160),width=3)
    for x,y,c,ph in bulbs:
        glow=0.65+0.35*math.sin(2*math.pi*t/2.5+ph)
        r=26*glow
        d.ellipse([x-r,y-r,x+r,y+r],fill=c+(int(45*glow),))
        d.ellipse([x-7,y-7,x+7,y+7],fill=c+(235,))
        d.ellipse([x-3,y-3,x+3,y+3],fill=(255,255,255,255))
    yy=(sy+speed*t)%H
    xx=sx+sway*np.sin(2*math.pi*t/3+phase)
    for x,y,r in zip(xx,yy,sr):
        d.ellipse([x-r,y-r,x+r,y+r],fill=(255,255,255,190))
    if f==45: preview=im.copy()
    proc.stdin.write(im.tobytes())
proc.stdin.close(); proc.wait()
bg=Image.new("RGBA",(W,H),(8,10,24,255)); bg.alpha_composite(preview)
bg.convert("RGB").save("/tmp/vcache/stage/lights/lights-snow-preview.jpg",quality=88)
print("done",proc.returncode)
