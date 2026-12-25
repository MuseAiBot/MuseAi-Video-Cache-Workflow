#!/usr/bin/env python3
"""MuseAi Video Builder, new daily builder. No dates at top.
Exact flow from Git-FED videos: B&W hook 5s smooth slow push-in (7680
upscale before zoompan, no shake, vignette) -> intro (never change/edit)
-> main -> AI SUMMARY card (his raw Streamlabs summary audio over card)
-> THIS VIDEO IS BROUGHT TO YOU BY -> commercial (never change/edit)
-> Thanks for watching / Like / Subscribe end (full, never change/edit).
Main: avatar 300px fake-flip sway (real horizontal flip illusion plus
sway, rebuilt every build, reused once completed), like check streamer
live chat style, smaller, narrow right column, 100% transparent
background, bots only never automated, each bot color coordinated
(badge and name in that bot color, message white, never all white),
thoughts from build transcript never random, thick Adobe pop-up
subtitles words pop in one by one current word yellow, memes, pop
cards (rounded translucent card, colored icon, title and sub line),
no pink effect, lights removed.
Build attack plan: remove silence first, transcript first, mark hook,
captions/meme placements/like check/pop card ready before encode,
presets everything, workers one at a time, cache every part in GitHub,
never Drive, no scatter pieces. Builder deletes old normalized cache
and builds new daily, never uses old cache, asset cache never deleted.
All builders and workers replaced daily.
Sounds: semi-bad duck, shit/bullshit/shitty never censored, serious
bruh, caught gotcha, monumental drum roll, shocking crowd gasp, real
bad dolphin lowered, never louder than voice. Music silent intro,
super low main only, off summary/commercial/end. Audio optimization:
one loudness target -16 LUFS, no silence over 2 seconds anywhere.
Simple, cut corners, no face zooming. Never publish. Draft only.
"""
import argparse, base64, hashlib, json, math, os, subprocess, sys, textwrap, urllib.request

def run(cmd, inp=None):
    print("+", " ".join(cmd[:12]), "...", flush=True)
    r = subprocess.run(cmd, input=inp, capture_output=True)
    if r.returncode:
        print(r.stderr.decode(errors="ignore")[-3000:]); sys.exit(r.returncode)
    return r

def probe(p):
    r = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration,size",
        "-of","json",p], capture_output=True, text=True)
    d = json.loads(r.stdout)["format"]; return float(d["duration"]), int(d["size"])

LOUD = "loudnorm=I=-16:TP=-1.5:LRA=11"
VF = "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p"
FONTB = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FONTR = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def daily_fresh_cache(cache_dir="cache"):
    import datetime, glob
    norm = os.path.join(cache_dir, "normalized"); os.makedirs(norm, exist_ok=True)
    stamp = os.path.join(norm, ".built-date"); today = datetime.date.today().isoformat()
    old = open(stamp).read().strip() if os.path.exists(stamp) else ""
    if old != today:
        for f in glob.glob(os.path.join(norm, "*.mp4")):
            os.remove(f); print("DELETE OLD CACHE", f)
        open(stamp, "w").write(today); print("BUILD NEW CACHE DAILY", today)
    return today

def segment(src, out, vf, af, ss=None, t=None, extra_inputs=None, fc=None):
    import shutil
    norm = os.path.join("cache", "normalized", os.path.basename(out))
    if os.path.basename(out) in ("02-intro.mp4","05-brought.mp4","06-commercial.mp4","07-end.mp4") \
            and os.path.exists(norm) and os.path.getsize(norm) > 10000:
        shutil.copy(norm, out); print("CACHE REUSE", norm); return probe(out)
    cmd = ["ffmpeg","-y","-v","error"]
    if src.lower().endswith((".png",".jpg",".jpeg")): cmd += ["-loop","1","-framerate","30"]
    if ss is not None: cmd += ["-ss", str(ss)]
    if t is not None: cmd += ["-t", str(t)]
    cmd += ["-i", src]
    for e in (extra_inputs or []): cmd += e
    if fc: cmd += ["-filter_complex", fc, "-map","[v]","-map","[a]"]
    else: cmd += ["-vf", vf, "-af", af]
    cmd += ["-c:v","libx264","-preset","veryfast","-crf","20","-c:a","aac",
            "-b:a","160k","-ar","48000","-ac","2", out]
    run(cmd)
    if os.path.basename(out) in ("02-intro.mp4","05-brought.mp4","06-commercial.mp4","07-end.mp4"):
        os.makedirs(os.path.dirname(norm), exist_ok=True); shutil.copy(out, norm)
        print("CACHE SAVE LOCAL", norm)
    return probe(out)

def sha(p):
    h = hashlib.sha256()
    with open(p,"rb") as f:
        for b in iter(lambda: f.read(1<<20), b""): h.update(b)
    return h.hexdigest()

def save_cache_github(files, repo="MuseAiBot/MuseAi-Video-Cache-Workflow"):
    cfg = json.load(open(os.path.expanduser("~/.config/connections/github-museaibot.json")))
    tok = cfg.get("classic_pat") or cfg.get("fine_grained_pat")
    out = []
    for path, local in files:
        data = open(local,"rb").read(); sha1 = None
        try:
            req = urllib.request.Request(f"https://api.github.com/repos/{repo}/contents/{path}",
                headers={"Authorization": f"Bearer {tok}", "Accept":"application/vnd.github+json"})
            sha1 = json.load(urllib.request.urlopen(req)).get("sha")
        except Exception: pass
        body = {"message": f"Cache {path}", "content": base64.b64encode(data).decode(), "branch":"main"}
        if sha1: body["sha"] = sha1
        req = urllib.request.Request(f"https://api.github.com/repos/{repo}/contents/{path}",
            data=json.dumps(body).encode(), method="PUT",
            headers={"Authorization": f"Bearer {tok}", "Accept":"application/vnd.github+json",
                     "Content-Type":"application/json"})
        with urllib.request.urlopen(req) as r: out.append((path, len(data), r.status))
        print("CACHE SAVED", path, len(data))
    return out

def esc(s): return s.replace("\\","\\\\").replace(":","\\:").replace("'","\\'").replace("%","\\%")

# ---------- avatar fake-flip sway ----------
def make_avatar_loop(cutout, out, seconds=4, fps=30, height=300):
    """Real fake-flip: width compresses, mirrors, expands, plus sway/bob/tilt.
    Canvas 400x340, avatar 300px tall. Alpha qtrle mov, loopable."""
    from PIL import Image
    av = Image.open(cutout).convert("RGBA")
    av = av.crop(av.getchannel("A").getbbox())
    w = round(av.width * height / av.height); av = av.resize((w, height), Image.LANCZOS)
    W, H = 400, 340
    frames = []
    for i in range(seconds * fps):
        t = i / fps
        phase = 2 * math.pi * t / 2.0            # one flip cycle every 2s
        sx = math.cos(phase)                      # 1 -> 0 -> -1 -> 0 -> 1
        fw = max(24, round(w * max(0.16, abs(sx))))
        img = av.resize((fw, height), Image.LANCZOS)
        if sx < 0: img = img.transpose(Image.FLIP_LEFT_RIGHT)
        img = img.rotate(3.0 * math.sin(phase), resample=Image.BICUBIC, expand=True)
        canvas = Image.new("RGBA", (W, H), (0,0,0,0))
        x = (W - img.width)//2 + round(14 * math.sin(phase))
        y = (H - img.height)//2 + round(6 * math.sin(2*phase))
        canvas.alpha_composite(img, (x, y))
        frames.append(canvas.tobytes())
    run(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgba",
         "-s", f"{W}x{H}", "-r", str(fps), "-i","-",
         "-c:v","qtrle","-pix_fmt","argb", out], inp=b"".join(frames))
    print("AVATAR FAKE-FLIP SWAY", out, os.path.getsize(out), "canvas", W, H, "height", height)
    return out

# ---------- like check: streamer live chat, smaller, color coordinated ----------
# (badge, name, bot color, message, at second in main) thoughts from transcript
LIKE = [
    ("BOT","MuseBot_1",(255,140,0),  "demon cut in half??", 2),
    ("MOD","MuseBot_2",(255,80,90),  "perfect form = Cell", 4.5),
    ("BOT","MuseBot_3",(255,140,0),  "halted, not killed", 7),
    ("BOT","MuseBot_4",(255,170,60), "black clover s2 ep10", 9.5),
    ("MOD","MuseBot_5",(170,130,255),"that form was serious", 12),
    ("BOT","MuseBot_6",(255,80,90),  "perfect form halted", 14.5),
    ("BOT","MuseBot_7",(255,140,0),  "demon was serious", 17),
    ("MOD","MuseBot_8",(0,200,255),  "ep10 hits different", 19.5),
]

def make_like_check(work):
    """Transparent PNG per cumulative state. Narrow 360px column, small
    21px colored name with matching badge, 19px white message under it,
    header like a streamer live chat. No background box."""
    from PIL import Image, ImageDraw, ImageFont
    W, H = 360, 620
    fb = ImageFont.truetype(FONTB, 20); fm = ImageFont.truetype(FONTR, 18)
    fh = ImageFont.truetype(FONTB, 19); fs = ImageFont.truetype(FONTR, 14)
    fbd = ImageFont.truetype(FONTB, 14)
    paths = []
    for n in range(1, len(LIKE)+1):
        im = Image.new("RGBA", (W,H), (0,0,0,0)); d = ImageDraw.Draw(im)
        def text(xy, s, font, fill):
            d.text((xy[0]+2, xy[1]+2), s, font=font, fill=(0,0,0,220))
            d.text(xy, s, font=font, fill=fill+(255,))
        d.ellipse([2,6,16,20], fill=(255,40,40,255))
        text((22,2), "LIVE CHAT", fh, (255,255,255))
        text((22,26), "thoughts only, no fact-check", fs, (220,220,220))
        y = 56
        for badge, name, color, msg, _t in LIKE[:n]:
            text((0,y+2), badge, fbd, (170,130,255) if badge=="BOT" else (0,230,160))
            bw = d.textlength(badge, font=fbd) + 8
            text((bw,y-1), name, fb, color)            # name in bot color
            y += 24
            for line in textwrap.wrap(msg, 30):          # message white
                text((2,y), line, fm, (255,255,255)); y += 23
            y += 9
        p = os.path.join(work, f"like-{n}.png"); im.save(p); paths.append(p)
    print("LIKE CHECK streamer small color coordinated", paths)
    return paths

# ---------- pop card ----------
def make_pop_card(work, title="BLACK CLOVER S2 EP10", sub="perfect form halted", color=(255,170,0)):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 540, 150
    im = Image.new("RGBA", (W,H), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([2,2,W-3,H-3], radius=22, fill=(8,8,14,205),
                        outline=color+(255,), width=3)
    d.ellipse([24,35,104,115], fill=color+(255,))
    d.polygon([(58,55),(58,95),(90,75)], fill=(10,10,10,255))  # play icon
    d.text((124,34), title, font=ImageFont.truetype(FONTB,34), fill=(255,255,255,255))
    d.text((124,82), sub, font=ImageFont.truetype(FONTB,28), fill=color+(255,))
    p = os.path.join(work, "pop-card.png"); im.save(p)
    print("POP CARD", p, os.path.getsize(p))
    return p

def make_summary_card(out, title, lines, stats, thought, grade, avatar):
    from PIL import Image, ImageDraw, ImageFont
    W,H = 1920,1080; im = Image.new("RGB",(W,H),(5,5,8)); d = ImageDraw.Draw(im)
    gold = (201,162,39); d.rectangle([45,40,W-45,H-40], outline=gold, width=3)
    F = lambda n,s: ImageFont.truetype(f"/usr/share/fonts/truetype/noto/{n}", s)
    def center(txt,y,font,fill):
        w = d.textlength(txt, font=font); d.text(((W-w)/2,y), txt, font=font, fill=fill)
    center("AI SUMMARY",80,F("NotoSans-Bold.ttf",64),gold)
    center(title,175,F("NotoSans-Bold.ttf",52),(255,255,255))
    d.line([W/2-520,255,W/2+520,255], fill=(90,80,40), width=2)
    y = 320
    for l in lines[:3]:
        center(l,y,F("NotoSans-Regular.ttf",42),(235,235,235)); y += 66
    if stats: center(stats,700,F("NotoSans-Regular.ttf",38),gold)
    if thought:
        d.rounded_rectangle([300,800,1150,915], radius=18, outline=(160,140,80), width=2)
        d.text((335,840), thought[:58], font=F("NotoSans-Bold.ttf",30), fill=(255,255,255))
    center("Muse AI",950,F("NotoSans-Regular.ttf",28),(170,170,170))
    if grade:
        stamp = Image.new("RGBA",(300,170),(0,0,0,0)); sd = ImageDraw.Draw(stamp)
        sd.rounded_rectangle([8,8,292,162], radius=24, outline=gold+(255,), width=6)
        sd.text((125,35), grade, font=F("NotoSans-Bold.ttf",72), fill=gold)
        r = stamp.rotate(10, expand=True); im.paste(r,(W-430,80),r)
    if os.path.exists(avatar):
        av = Image.open(avatar).convert("RGBA"); av.thumbnail((250,250))
        im.paste(av,(15,H-265),av)
    im.save(out); return out

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--source",required=True); a.add_argument("--cache",default="cache")
    a.add_argument("--transcript",required=True); a.add_argument("--out",default="test60.mp4")
    a.add_argument("--hook-start",type=float,required=True)
    a.add_argument("--main-start",type=float,required=True); a.add_argument("--main-end",type=float,required=True)
    a.add_argument("--episode",type=int,default=2); a.add_argument("--summary-text",default="")
    a.add_argument("--summary-title",default=""); a.add_argument("--summary-lines",default="")
    a.add_argument("--summary-stats",default=""); a.add_argument("--summary-thought",default="")
    a.add_argument("--summary-grade",default=""); a.add_argument("--summary-seconds",type=float,default=8)
    a.add_argument("--summary-audio",default=""); a.add_argument("--work",default="work")
    x = a.parse_args(); os.makedirs(x.work, exist_ok=True); C = x.cache; daily_fresh_cache(C)
    main_len = x.main_end - x.main_start
    tr = json.load(open(x.transcript))
    words = [w for s in tr for w in s["words"] if x.main_start <= w["s"] < x.main_end]
    # build attack plan: subtitles, like check, pop card, avatar ready before encode
    ass = os.path.join(x.work,"subs.ass")
    with open(ass,"w") as f:
        f.write("[Script Info]\nPlayResX: 1920\nPlayResY: 1080\n[V4+ Styles]\n"
          "Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginV\n"
          "Style: D,Noto Sans Condensed,72,&H00FFFFFF,&H00000000,&H64000000,-1,1,6,3,2,42\n[Events]\n"
          "Format: Layer,Start,End,Style,Text\n")
        for i in range(0,len(words),4):
            chunk = words[i:i+4]
            for j,w in enumerate(chunk):
                t0 = w["s"]-x.main_start
                t1 = (chunk[j+1]["s"] if j+1 < len(chunk) else w["e"]) - x.main_start
                shown = []
                for k,c in enumerate(chunk[:j+1]):
                    if k == j: shown.append(r"{\c&H0000E6FF&\fscx112\fscy112\t(0,110,\fscx100\fscy100)}"+c["w"])
                    else: shown.append(c["w"])
                fmt = lambda t: f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
                f.write(f"Dialogue: 0,{fmt(t0)},{fmt(max(t1,t0+0.12))},D,{' '.join(shown)}\n")
    like_paths = make_like_check(x.work)
    pop_path = make_pop_card(x.work)
    avatar_loop = make_avatar_loop(f"{C}/avatar-cutout.png", f"{C}/avatar-loop.mov")
    main_text = " ".join(w["w"] for w in words).lower()
    sounds = [n for trig,n in [("serious","bruh-are-you-serious-low"),
              ("caught","gotcha-caught-low"),("shocking","crowd-gasp-shocking-low")]
              if trig in main_text]
    plan = {"hook_start":x.hook_start,"main":[x.main_start,x.main_end],"words":len(words),
            "sounds_triggered":sounds,"memes":["meme-001.jpg@main+3","meme-002.jpg@main+11"],
            "pop_card":"main+16 rounded translucent colored icon",
            "like_check":"streamer live chat same size same place as reference, 360px column at x1542 y140, bot badge+name color coordinated, message white, transparent, bots only, transcript thoughts",
            "avatar":"fake-flip sway 300px, flip cycle 2s, rebuilt every build"}
    json.dump(plan, open(os.path.join(x.work,"build-plan.json"),"w"), indent=1)
    print("PLAN", plan)
    parts = []
    parts.append(segment(x.source, f"{x.work}/01-hook.mp4",
        "scale=7680:4320:flags=lanczos,zoompan=z='1+0.14*on/149':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=30,hue=s=0,vignette=angle=PI/6,format=yuv420p",
        f"aresample=48000,{LOUD}", ss=x.hook_start, t=5))
    parts.append(segment(f"{C}/intro.mp4", f"{x.work}/02-intro.mp4", VF, f"aresample=48000,{LOUD}"))
    # main inputs: 0 source, 1 avatar, 2 meme1, 3 meme2, 4 pop, 5.. like states
    like_fc = ""
    prev = "bm2"
    # pop card first so like check stays on top right
    fc = (f"[0:v]{VF}[base];"
        f"[1:v]fps=30[av];[base][av]overlay=W-w-10:H-h-70[ba];"
        f"[2:v]scale=700:-1[m1];[ba][m1]overlay=(W-w)/2:(H-h)/2:enable='between(t,3,5.5)'[bm];"
        f"[3:v]scale=700:-1[m2];[bm][m2]overlay=(W-w)/2:(H-h)/2:enable='between(t,11,13.5)'[bm2];"
        f"[4:v]format=rgba,fade=t=in:st=16:d=0.3:alpha=1,fade=t=out:st=19.2:d=0.3:alpha=1[pop];"
        f"[bm2][pop]overlay=50:70:enable='between(t,16,19.5)'[bp];")
    prev = "bp"
    for i, (_b,_n,_c,_m,t) in enumerate(LIKE):
        t_end = LIKE[i+1][4] if i+1 < len(LIKE) else main_len
        fc += f"[{prev}][{5+i}:v]overlay=W-w-18:140:enable='between(t,{t},{t_end})'[bl{i}];"
        prev = f"bl{i}"
    fc += (f"[{prev}]subtitles={ass}[v];"
        f"[0:a]silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.2,"
        f"apad,atrim=0:{main_len},aresample=48000,{LOUD}[a]")
    extra = [["-stream_loop","-1","-t",str(main_len),"-i",avatar_loop],
             ["-loop","1","-t",str(main_len),"-i",f"{C}/memes/meme-001.jpg"],
             ["-loop","1","-t",str(main_len),"-i",f"{C}/memes/meme-002.jpg"],
             ["-loop","1","-framerate","30","-t",str(main_len),"-i",pop_path]]
    extra += [["-loop","1","-t",str(main_len),"-i",p] for p in like_paths]
    parts.append(segment(x.source, f"{x.work}/03-main.mp4", None, None,
        ss=x.main_start, t=main_len, extra_inputs=extra, fc=fc))
    card = os.path.join(x.work,"summary-card.png")
    make_summary_card(card, x.summary_title or (x.summary_text or "Summary"),
        [l for l in x.summary_lines.split("|") if l] or ["Main point.","Second point.","My thoughts only."],
        x.summary_stats, x.summary_thought, x.summary_grade, f"{C}/avatar-cutout.png")
    summ_src = x.summary_audio or x.source
    summ_ss = None if x.summary_audio else x.main_end - x.summary_seconds
    fc3 = f"[0:v]scale=1920:1080,fps=30,format=yuv420p[v];[1:a]aresample=48000,{LOUD}[a]"
    parts.append(segment(card, f"{x.work}/04-summary.mp4", None, None, t=x.summary_seconds,
        extra_inputs=[(["-ss",str(summ_ss)] if summ_ss is not None else []) +
                      ["-t",str(x.summary_seconds),"-i",summ_src]], fc=fc3))
    brought = f"{C}/brought-to-you-by.mp4"
    if os.path.exists(brought):
        parts.append(segment(brought, f"{x.work}/05-brought.mp4", VF, f"aresample=48000,{LOUD}"))
    else:
        parts.append(segment(card, f"{x.work}/05-brought.mp4",
            "scale=1920:1080,drawbox=x=0:y=0:w=iw:h=ih:color=black:t=fill,"
            f"drawtext=fontfile={FONT}:text='THIS VIDEO IS BROUGHT TO YOU BY':fontsize=54:fontcolor=yellow:x=(w-tw)/2:y=(h-th)/2,format=yuv420p",
            f"aresample=48000,{LOUD}", t=2.4))
    com = 1 if x.episode % 2 else 2
    parts.append(segment(f"{C}/commercial-{com}.mp4", f"{x.work}/06-commercial.mp4", VF, f"aresample=48000,{LOUD}"))
    end = f"{C}/thanks-like-subscribe.mp4"
    if not os.path.exists(end): end = f"{C}/subscribe-card.mp4"
    parts.append(segment(end, f"{x.work}/07-end.mp4", VF, f"aresample=48000,{LOUD}"))
    lst = os.path.join(x.work,"list.txt")
    names = ["01-hook","02-intro","03-main","04-summary","05-brought","06-commercial","07-end"]
    open(lst,"w").write("".join(f"file '{os.path.abspath(x.work)}/{n}.mp4'\n" for n in names))
    run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",lst,"-c","copy",x.out])
    dur, size = probe(x.out)
    print("PARTS", list(zip(names,parts))); print("OUT", x.out, dur, size, sha(x.out))

if __name__ == "__main__": main()
