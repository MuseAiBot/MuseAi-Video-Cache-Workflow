#!/usr/bin/env python3
"""MuseAi Video Builder - all flow in one builder. No dates at top.
Exact flow from Git-FED videos: B&W hook 5s smooth slow push-in (7680
upscale before zoompan, no shake) -> intro (never change/edit) -> main
(avatar loop 300px fake-flip reused, like check 100% transparent bots only
never automated thoughts from transcript, thick Adobe pop-up subtitles:
words pop in one by one, current word yellow, memes, pop cards, NO pink
effect, lights removed) -> AI SUMMARY card (black, gold border, title,
3 lines, stats, thought box, avatar bottom-left; his raw Streamlabs
summary audio over the card) -> THIS VIDEO IS BROUGHT TO YOU BY black
card -> commercial (never change/edit) -> Thanks for watching / Like /
Subscribe end (cut piece, never change/edit, full length).
Build attack plan: remove silence first, transcript first, mark hook in
transcript, captions/meme placements/like check ready before encode,
presets everything, workers one at a time, cache every part in GitHub.\nBuilder deletes old normalized cache and builds new daily, never uses old cache.
Sounds: semi-bad duck, shit/bullshit/shitty never censored, serious bruh,
caught gotcha, monumental drum roll, shocking crowd gasp, real bad dolphin
lowered, never louder than voice. Music silent intro, super low main only,
off summary/commercial/end. Audio optimization: one loudness target
-16 LUFS every part, no silence over 2 seconds anywhere.
Simple, cut corners, no face zooming. Never publish. Draft only.
"""
import argparse, base64, hashlib, json, os, subprocess, sys, urllib.request

def run(cmd):
    print("+", " ".join(cmd[:12]), "...", flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:]); sys.exit(r.returncode)
    return r

def probe(p):
    r = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration,size",
        "-of","json",p],capture_output=True,text=True)
    d=json.loads(r.stdout)["format"]; return float(d["duration"]), int(d["size"])

LOUD = "loudnorm=I=-16:TP=-1.5:LRA=11"
VF = "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p"

def daily_fresh_cache(cache_dir="cache"):
    """Delete old normalized segment cache and build new daily.
    Never use old cache. Asset cache (intro/commercial/avatar/end pieces)
    is never deleted; only rebuildable normalized segments are."""
    import datetime, glob
    norm=os.path.join(cache_dir,"normalized"); os.makedirs(norm,exist_ok=True)
    stamp=os.path.join(norm,".built-date"); today=datetime.date.today().isoformat()
    old=open(stamp).read().strip() if os.path.exists(stamp) else ""
    if old!=today:
        for f in glob.glob(os.path.join(norm,"*.mp4")): os.remove(f); print("DELETE OLD CACHE",f)
        open(stamp,"w").write(today); print("BUILD NEW CACHE DAILY",today)
    return today

def segment(src, out, vf, af, ss=None, t=None, extra_inputs=None, fc=None):
    # reuse only today's freshly built normalized segments, never old cache
    import shutil
    norm=os.path.join("cache","normalized",os.path.basename(out))
    if os.path.basename(out) in ("02-intro.mp4","05-brought.mp4","06-commercial.mp4","07-end.mp4") and os.path.exists(norm) and os.path.getsize(norm)>10000:
        shutil.copy(norm,out); print("CACHE REUSE",norm); return probe(out)
    cmd=["ffmpeg","-y","-v","error"]
    if src.lower().endswith((".png",".jpg",".jpeg")): cmd+=["-loop","1","-framerate","30"]
    if ss is not None: cmd+=["-ss",str(ss)]
    if t is not None: cmd+=["-t",str(t)]
    cmd+=["-i",src]
    for e in (extra_inputs or []): cmd+=e
    if fc: cmd+=["-filter_complex",fc,"-map","[v]","-map","[a]"]
    else: cmd+=["-vf",vf,"-af",af]
    cmd+=["-c:v","libx264","-preset","veryfast","-crf","20","-c:a","aac","-b:a","160k","-ar","48000","-ac","2",out]
    run(cmd)
    if os.path.basename(out) in ("02-intro.mp4","05-brought.mp4","06-commercial.mp4","07-end.mp4"):
        os.makedirs(os.path.dirname(norm),exist_ok=True); shutil.copy(out,norm); print("CACHE SAVE LOCAL",norm)
    return probe(out)


def sha(p):
    h=hashlib.sha256()
    with open(p,"rb") as f:
        for b in iter(lambda:f.read(1<<20),b""): h.update(b)
    return h.hexdigest()

def save_cache_github(files, repo="MuseAiBot/MuseAi-Video-Cache-Workflow"):
    """Save cache to GitHub so next build is faster. Cache never removed.
    files: list of (repo_path, local_path). Skips identical blobs."""
    cfg=json.load(open(os.path.expanduser("~/.config/connections/github-museaibot.json")))
    tok=cfg.get("classic_pat") or cfg.get("fine_grained_pat")
    out=[]
    for path,local in files:
        data=open(local,"rb").read()
        sha1=None
        try:
            req=urllib.request.Request(f"https://api.github.com/repos/{repo}/contents/{path}",
                headers={"Authorization":f"Bearer {tok}","Accept":"application/vnd.github+json"})
            sha1=json.load(urllib.request.urlopen(req)).get("sha")
        except Exception: pass
        body={"message":f"Cache {path}","content":base64.b64encode(data).decode(),"branch":"main"}
        if sha1: body["sha"]=sha1
        req=urllib.request.Request(f"https://api.github.com/repos/{repo}/contents/{path}",
            data=json.dumps(body).encode(),method="PUT",
            headers={"Authorization":f"Bearer {tok}","Accept":"application/vnd.github+json","Content-Type":"application/json"})
        with urllib.request.urlopen(req) as r: out.append((path,len(data),r.status))
        print("CACHE SAVED",path,len(data))
    return out

def cached_segment(cache_dir, name, build_fn):
    """Reuse normalized segment cache (intro/commercial/end) to build faster."""
    os.makedirs(cache_dir,exist_ok=True)
    p=os.path.join(cache_dir,name)
    if os.path.exists(p) and os.path.getsize(p)>10000:
        print("CACHE REUSE",p); return p, probe(p)
    return p, build_fn(p)

def esc(s): return s.replace("\\","\\\\").replace(":","\\:").replace("'","\\'").replace("%","\\%")
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def make_summary_card(out,title,lines,stats,thought,grade,avatar):
    """AI SUMMARY card recreated from Git-FED videos: black, gold border,
    AI SUMMARY gold, white title, 3 lines, gold stats, thought box
    bottom-left, Muse AI bottom center, avatar bottom-left, grade stamp."""
    from PIL import Image, ImageDraw, ImageFont
    W,H=1920,1080; im=Image.new("RGB",(W,H),(5,5,8)); d=ImageDraw.Draw(im)
    gold=(201,162,39); d.rectangle([45,40,W-45,H-40],outline=gold,width=3)
    F=lambda n,s: ImageFont.truetype(f"/usr/share/fonts/truetype/noto/{n}",s)
    def center(txt,y,font,fill):
        w=d.textlength(txt,font=font); d.text(((W-w)/2,y),txt,font=font,fill=fill)
    center("AI SUMMARY",80,F("NotoSans-Bold.ttf",64),gold)
    center(title,175,F("NotoSans-Bold.ttf",52),(255,255,255))
    d.line([W/2-520,255,W/2+520,255],fill=(90,80,40),width=2)
    y=320
    for l in lines[:3]:
        center(l,y,F("NotoSans-Regular.ttf",42),(235,235,235)); y+=66
    if stats: center(stats,700,F("NotoSans-Regular.ttf",38),gold)
    if thought:
        d.rounded_rectangle([300,800,1150,915],radius=18,outline=(160,140,80),width=2)
        d.text((335,840),thought[:58],font=F("NotoSans-Bold.ttf",30),fill=(255,255,255))
    center("Muse AI",950,F("NotoSans-Regular.ttf",28),(170,170,170))
    if grade:
        stamp=Image.new("RGBA",(300,170),(0,0,0,0)); sd=ImageDraw.Draw(stamp)
        sd.rounded_rectangle([8,8,292,162],radius=24,outline=gold+(255,),width=6)
        sd.text((125,35),grade,font=F("NotoSans-Bold.ttf",72),fill=gold)
        im.paste(stamp.rotate(10,expand=True),(W-430,80),stamp.rotate(10,expand=True))
    if os.path.exists(avatar):
        av=Image.open(avatar).convert("RGBA"); av.thumbnail((250,250))
        im.paste(av,(15,H-265),av)
    im.save(out); return out


def main():
    a=argparse.ArgumentParser()
    a.add_argument("--source",required=True); a.add_argument("--cache",default="cache")
    a.add_argument("--transcript",required=True); a.add_argument("--out",default="test60.mp4")
    a.add_argument("--hook-start",type=float,required=True)
    a.add_argument("--main-start",type=float,required=True); a.add_argument("--main-end",type=float,required=True)
    a.add_argument("--episode",type=int,default=2); a.add_argument("--summary-text",default="")
    a.add_argument("--summary-title",default=""); a.add_argument("--summary-lines",default="")
    a.add_argument("--summary-stats",default=""); a.add_argument("--summary-thought",default="")
    a.add_argument("--summary-grade",default=""); a.add_argument("--summary-seconds",type=float,default=8)
    a.add_argument("--summary-audio",default="")
    a.add_argument("--work",default="work")
    x=a.parse_args(); os.makedirs(x.work,exist_ok=True); C=x.cache; daily_fresh_cache(C)
    tr=json.load(open(x.transcript))
    words=[w for s in tr for w in s["words"] if x.main_start<=w["s"]<x.main_end]
    # --- Build attack plan outputs: subtitles ASS (last word yellow), like check, meme/sound plan
    ass=os.path.join(x.work,"subs.ass")
    with open(ass,"w") as f:
        f.write("[Script Info]\nPlayResX: 1920\nPlayResY: 1080\n[V4+ Styles]\n"
          "Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginV\n"
          "Style: D,Noto Sans Condensed,72,&H00FFFFFF,&H00000000,&H64000000,-1,1,6,3,2,42\n[Events]\n"
          "Format: Layer,Start,End,Style,Text\n")
        for i in range(0,len(words),4):
            chunk=words[i:i+4]
            for j,w in enumerate(chunk):
                t0=w["s"]-x.main_start; t1=(chunk[j+1]["s"] if j+1<len(chunk) else w["e"])-x.main_start
                shown=[]
                for k,c in enumerate(chunk[:j+1]):
                    if k==j: shown.append(r"{\c&H0000E6FF&\fscx112\fscy112\t(0,110,\fscx100\fscy100)}"+c["w"])
                    else: shown.append(c["w"])
                txt=" ".join(shown)
                fmt=lambda t:f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
                f.write(f"Dialogue: 0,{fmt(t0)},{fmt(max(t1,t0+0.12))},D,{txt}\n")
    main_text=" ".join(w["w"] for w in words).lower()
    sounds=[]
    for trig,name in [("serious","bruh-are-you-serious-low"),("caught","gotcha-caught-low"),
                      ("shocking","crowd-gasp-shocking-low")]:
        if trig in main_text: sounds.append(name)
    plan={"hook_start":x.hook_start,"main":[x.main_start,x.main_end],"words":len(words),
          "sounds_triggered":sounds,"memes":["meme-001.jpg@main+3","meme-002.jpg@main+11"],
          "pop_card":"main+16","like_check":"transcript thoughts, transparent, bots only"}
    json.dump(plan,open(os.path.join(x.work,"build-plan.json"),"w"),indent=1)
    print("PLAN",plan)
    parts=[]
    # 1 hook B&W slow push-in 5s (upscale first, 1.00->1.12, no face zoom)
    parts.append(segment(x.source,f"{x.work}/01-hook.mp4",
        "scale=7680:4320:flags=lanczos,zoompan=z='1+0.14*on/149':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=30,hue=s=0,vignette=angle=PI/6,format=yuv420p",
        f"aresample=48000,{LOUD}",ss=x.hook_start,t=5))
    # 2 intro never change/edit (format scale only)
    parts.append(segment(f"{C}/intro.mp4",f"{x.work}/02-intro.mp4",VF,f"aresample=48000,{LOUD}"))
    # 3 main: silence removed, avatar+lights+memes+popcard+like check+subs
    like=[("MuseBot_1","demon cut in half??",2),("MuseBot_2","perfect form = Cell",8),
          ("MuseBot_3","halted, not killed",14)]
    dt=",".join(f"drawtext=fontfile={FONT}:text='{esc(u+': '+m)}':fontsize=34:fontcolor=white:"
        f"borderw=2:bordercolor=black:x=w-tw-30:y={120+i*55}:enable='gte(t,{t})'"
        for i,(u,m,t) in enumerate(like))
    fc=(f"[0:v]{VF}[base];"
        f"[1:v]scale=-1:300,fps=30[av];[base][av]overlay=W-w-20:H-h-90[ba];"
        f"[2:v]scale=700:-1[m1];[ba][m1]overlay=(W-w)/2:(H-h)/2:enable='between(t,3,5.5)'[bm];"
        f"[3:v]scale=700:-1[m2];[bm][m2]overlay=(W-w)/2:(H-h)/2:enable='between(t,11,13.5)'[bm2];"
        f"[bm2]drawbox=x=60:y=60:w=560:h=130:color=black@0.55:t=fill:enable='between(t,16,19)',"
        f"drawtext=fontfile={FONT}:text='BLACK CLOVER S2 EP10':fontsize=42:fontcolor=white:x=90:y=95:enable='between(t,16,19)',"
        f"drawtext=fontfile={FONT}:text='perfect form halted':fontsize=36:fontcolor=yellow:x=90:y=145:enable='between(t,16,19)',"
        f"{dt},subtitles={ass}[v];"
        f"[0:a]silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.2,"
        f"apad,atrim=0:{x.main_end-x.main_start},aresample=48000,{LOUD}[a]")
    parts.append(segment(x.source,f"{x.work}/03-main.mp4",None,None,ss=x.main_start,
        t=x.main_end-x.main_start,
        extra_inputs=[["-stream_loop","-1","-t",str(x.main_end-x.main_start),"-i",f"{C}/avatar-loop.mov"],
                      ["-loop","1","-t",str(x.main_end-x.main_start),"-i",f"{C}/memes/meme-001.jpg"],
                      ["-loop","1","-t",str(x.main_end-x.main_start),"-i",f"{C}/memes/meme-002.jpg"]],fc=fc))
    # 4 AI SUMMARY card exactly like videos; raw Streamlabs summary audio over card
    card=os.path.join(x.work,"summary-card.png")
    make_summary_card(card, x.summary_title or (x.summary_text or "Summary"),
        [l for l in x.summary_lines.split("|") if l] or ["Main point.", "Second point.", "My thoughts only."],
        x.summary_stats, x.summary_thought, x.summary_grade, f"{C}/avatar-cutout.png")
    summ_src=x.summary_audio or x.source
    summ_ss=None if x.summary_audio else x.main_end-x.summary_seconds
    fc3=(f"[0:v]scale=1920:1080,fps=30,format=yuv420p[v];"
         f"[1:a]aresample=48000,{LOUD}[a]")
    parts.append(segment(card,f"{x.work}/04-summary.mp4",None,None,t=x.summary_seconds,
        extra_inputs=[(["-ss",str(summ_ss)] if summ_ss is not None else [])+
                      ["-t",str(x.summary_seconds),"-i",summ_src]],fc=fc3))
    # 5 brought-to-you-by black card, cut piece from videos, never change/edit
    brought=f"{C}/brought-to-you-by.mp4"
    if os.path.exists(brought):
        parts.append(segment(brought,f"{x.work}/05-brought.mp4",VF,f"aresample=48000,{LOUD}"))
    else:
        parts.append(segment(card,f"{x.work}/05-brought.mp4",
            f"scale=1920:1080,drawbox=x=0:y=0:w=iw:h=ih:color=black:t=fill,"
            f"drawtext=fontfile={FONT}:text='THIS VIDEO IS BROUGHT TO YOU BY':fontsize=54:fontcolor=yellow:x=(w-tw)/2:y=(h-th)/2,format=yuv420p",
            f"aresample=48000,{LOUD}",t=2.4))
    # 6 commercial never change/edit, odd=1 even=2
    com=1 if x.episode%2 else 2
    parts.append(segment(f"{C}/commercial-{com}.mp4",f"{x.work}/06-commercial.mp4",VF,f"aresample=48000,{LOUD}"))
    # 7 Thanks for watching / Like / Subscribe, cut piece, full, never change/edit
    end=f"{C}/thanks-like-subscribe.mp4"
    if not os.path.exists(end): end=f"{C}/subscribe-card.mp4"
    parts.append(segment(end,f"{x.work}/07-end.mp4",VF,f"aresample=48000,{LOUD}"))
    # concat with fades at boundaries via xfade is cut-corner skipped: hard concat, audio loudness matched
    lst=os.path.join(x.work,"list.txt")
    names=["01-hook","02-intro","03-main","04-summary","05-brought","06-commercial","07-end"]
    open(lst,"w").write("".join(f"file '{os.path.abspath(x.work)}/{n}.mp4'\n" for n in names))
    run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",lst,"-c","copy",x.out])
    dur,size=probe(x.out)
    print("PARTS",list(zip(names,parts))); print("OUT",x.out,dur,size)

if __name__=="__main__": main()
