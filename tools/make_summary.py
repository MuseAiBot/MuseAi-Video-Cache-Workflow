#!/usr/bin/env python3
"""Summary card 1920x1080 black/gold. Title, 3 takeaways, opinion box. No grade."""
import argparse, textwrap
from PIL import Image, ImageDraw, ImageFont
p=argparse.ArgumentParser()
p.add_argument("--title",required=True)
p.add_argument("--takeaway",action="append",required=True)
p.add_argument("--opinion",required=True)
p.add_argument("--output",required=True)
a=p.parse_args()
def font(size,bold=True):
    paths=["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for path in paths:
        try: return ImageFont.truetype(path,size)
        except Exception: pass
    return ImageFont.load_default()
im=Image.new("RGB",(1920,1080),(5,5,8)); d=ImageDraw.Draw(im)
d.rectangle([70,60,1850,1020],outline=(212,175,55),width=5)
d.text((120,105),"SUMMARY",font=font(44),fill=(212,175,55))
y=175
for line in textwrap.wrap(a.title,42):
    d.text((120,y),line,font=font(72),fill=(255,255,255)); y+=88
y+=25
for i,t in enumerate(a.takeaway[:3],1):
    d.ellipse([120,y+8,172,y+60],fill=(212,175,55))
    d.text((136,y+14),str(i),font=font(34),fill=(0,0,0))
    yy=y
    for line in textwrap.wrap(t,62):
        d.text((205,yy),line,font=font(44,False),fill=(240,240,240)); yy+=54
    y=max(yy,y+78)+18
d.rounded_rectangle([120,790,1800,965],radius=24,fill=(22,20,14),outline=(212,175,55),width=3)
d.text((160,815),"MY TAKE",font=font(34),fill=(212,175,55))
yy=865
for line in textwrap.wrap(a.opinion,78)[:2]:
    d.text((160,yy),line,font=font(40,False),fill=(255,255,255)); yy+=50
im.save(a.output,quality=92)
print(a.output)
