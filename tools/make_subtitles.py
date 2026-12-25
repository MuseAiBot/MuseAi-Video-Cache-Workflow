#!/usr/bin/env python3
"""Transparent subtitles, current word yellow, white other words.
Input JSON: [{"word":"hello","start":0.0,"end":0.4}, ...]
Output ASS 1920x1080. Adobe-style pop-up words, bottom, never clipped.
"""
import argparse, json
p=argparse.ArgumentParser(); p.add_argument("words_json"); p.add_argument("output_ass")
p.add_argument("--per-line",type=int,default=6)
a=p.parse_args()
words=json.load(open(a.words_json))
def ts(s):
    h=int(s//3600); m=int(s%3600//60); sec=s%60
    return f"{h}:{m:02d}:{sec:05.2f}"
head="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,Arial,54,&H00FFFFFF,&H0000FFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,4,2,2,120,120,70,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
lines=[]
for i in range(0,len(words),a.per_line):
    chunk=words[i:i+a.per_line]
    for j,w in enumerate(chunk):
        parts=[]
        for k,other in enumerate(chunk):
            text=other["word"].replace("{","").replace("}","")
            if k==j:
                parts.append(r"{\c&H00FFFF&}"+text+r"{\c&HFFFFFF&}")
            else:
                parts.append(text)
        start=w["start"]; end=chunk[j+1]["start"] if j+1<len(chunk) else w["end"]
        if end<=start: end=start+0.2
        lines.append(f"Dialogue: 0,{ts(start)},{ts(end)},Main,,0,0,0,,{' '.join(parts)}")
open(a.output_ass,"w").write(head+"\n".join(lines)+"\n")
print(a.output_ass,len(lines),"events")
