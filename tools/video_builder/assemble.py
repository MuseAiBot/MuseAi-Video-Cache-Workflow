#!/usr/bin/env python3
"""usage: assemble.py job.json OUT.mp4   (fresh temp work dir every run, no old cache)"""
import hashlib, json, os, subprocess as sp, sys, tempfile, time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from PIL import Image, ImageDraw, ImageFont
import proof

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_URL = "https://github.com/MuseAiBot/MuseAi-Video-Cache-Workflow.git"
AVATAR_SHA = "4e88dfb43f7a3c51"
FPS = 30                                   # main compositing; final is 60
CHAT = (1477, 138, 443, 554)               # x y w h
CARD = (40, 460, 470, 350)
MEME = (520, 140, 880, 680)                # subtitles live below y 850
AV_H = 300
FONT = "DejaVuSans-Bold.ttf"
ENC = ["-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]

def run(*a):
    sp.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)

def clock(sec):
    t = datetime.now(ZoneInfo("America/New_York")) + timedelta(seconds=sec)
    return t.strftime("%I:%M:%S %p EST")

def dur(p):
    return float(sp.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", p]))

# ---------- one locked cut list + remap ----------
def cut_list(src, lo, hi, work):
    sil = proof.silences(src, -35, 1.0, lo, hi - lo)
    keep, cur = [], lo
    for s, e in sil:
        a, b = lo + s + 0.25, lo + e - 0.25        # keep 0.25 s pad each side
        if b > a:
            keep.append((cur, a)); cur = b
    keep.append((cur, hi))
    keep = [(round(a*FPS)/FPS, round(b*FPS)/FPS) for a, b in keep]
    keep = [(a, b) for a, b in keep if b > a]
    json.dump(keep, open(f"{work}/cuts.json", "w"))
    return keep

def remap(t, keep):
    """source seconds -> cut timeline: kept time before t. Inside a cut snaps to the join."""
    return sum(max(0.0, min(t, b) - a) for a, b in keep)

def inside(t, keep):
    return any(a <= t < b for a, b in keep)

def cut_main(src, keep, out):
    g = []
    for i, (a, b) in enumerate(keep):
        g.append(f"[0:v]trim={a-keep[0][0]}:{b-keep[0][0]},setpts=PTS-STARTPTS[v{i}]")
        g.append(f"[0:a]atrim={a-keep[0][0]}:{b-keep[0][0]},asetpts=PTS-STARTPTS[a{i}]")
    g.append("".join(f"[v{i}][a{i}]" for i in range(len(keep))) +
             f"concat=n={len(keep)}:v=1:a=1[v][a]")
    run("-ss", keep[0][0], "-t", keep[-1][1]-keep[0][0], "-i", src, "-filter_complex", ";".join(g),
        "-map", "[v]", "-map", "[a]", "-r", FPS, *ENC, out)

# ---------- subtitles, main only ----------
def ass_time(t):
    cs = round(t * 100)
    return f"{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}"

def write_ass(words, path):
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV
Style: M,Roboto Condensed,72,&H00FFFFFF,&H00000000,&H00000000,-1,1,6,3,2,520,520,42

[Events]
Format: Layer, Start, End, Style, Text
"""
    lines = []
    for i in range(0, len(words), 4):
        chunk = words[i:i+4]
        for k, (w, s, e) in enumerate(chunk):
            nxt = chunk[k+1][1] if k+1 < len(chunk) else e
            done = " ".join(c[0] for c in chunk[:k])
            cur = r"{\c&H00FFFF&\fscx115\fscy115\t(0,90,\fscx100\fscy100)}" + w
            lines.append(f"Dialogue: 0,{ass_time(s)},{ass_time(nxt)},M,{done+' ' if done else ''}{cur}")
    open(path, "w").write(head + "\n".join(lines) + "\n")

# ---------- layers ----------
def wrap(d, text, font, width):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=font) <= width or not line: line = t
        else: out.append(line); line = w
    return out + [line]

def message(m):
    f, b = ImageFont.truetype(FONT, 22), ImageFont.truetype(FONT, 24)
    probe = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    rows = wrap(probe, m["text"], f, CHAT[2] - 40)
    im = Image.new("RGBA", (CHAT[2], 36 + 28*len(rows) + 10))
    d = ImageDraw.Draw(im)
    o = dict(stroke_width=2, stroke_fill="black")
    d.text((16, 2), m["name"], font=b, fill=m["color"], **o)
    for i, r in enumerate(rows):
        d.text((16, 34 + 28*i), r, font=f, fill="white", **o)
    return im

def chat_layer(t, shown):
    """header + divider, fills downward, then newest pinned to bottom and top leaves"""
    box = Image.new("RGBA", CHAT[2:])
    area = Image.new("RGBA", (CHAT[2], CHAT[3] - 50))
    total = sum(im.height for _, im in shown)
    y = min(0, area.height - total)
    for born, im in shown:
        slide = int(max(0, 1 - (t - born) / 0.25) * 40)
        area.paste(im, (0, y + slide), im); y += im.height
    d = ImageDraw.Draw(box)
    d.text((16, 6), "LIVE CHAT", font=ImageFont.truetype(FONT, 28), fill="white",
           stroke_width=2, stroke_fill="black")
    d.line((10, 46, CHAT[2]-10, 46), fill="white", width=2)
    box.paste(area, (0, 50), area)
    return box

def card(c):
    im = Image.new("RGBA", CARD[2:])
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((2, 2, CARD[2]-3, CARD[3]-3), 36, fill=(0, 0, 0, 235), outline=(0, 200, 255), width=5)
    d.ellipse((223, 40, 247, 64), fill=(0, 140, 255))
    small = ImageFont.truetype(FONT, 30)
    d.text((235, 115), c["top"], font=small, fill="white", anchor="mm")
    size = 72
    while True:
        big = ImageFont.truetype(FONT, size)
        rows = wrap(d, c["main"], big, CARD[2] - 50)
        if (len(rows) <= 2 and all(d.textlength(r, font=big) <= CARD[2]-50 for r in rows)) or size <= 28:
            break
        size -= 4
    for i, r in enumerate(rows):
        d.text((235, 205 + i*(size+10)), r, font=big, fill=(40, 150, 255), anchor="mm")
    return im

def fade(im, t, a, b, f=0.3):
    k = max(0.0, min(1.0, (t-a)/f, (b-t)/f))
    out = im.copy()
    out.putalpha(out.getchannel("A").point(lambda v: int(v*k)))
    return out

def avatar_frames(path):
    sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if not sha.startswith(AVATAR_SHA): sys.exit("FAIL: avatar is not the exact sway.webp")
    im, raw = Image.open(path), []
    for i in range(im.n_frames):
        im.seek(i); im.load()
        raw.append((im.convert("RGBA"), im.info["duration"] / 1000))
    boxes = [f.getchannel("A").getbbox() for f, _ in raw]
    top, right, bot = (min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))
    s = AV_H / (bot - top)                       # scaled at composite only, file untouched
    frames = [f.resize((round(f.width*s), round(f.height*s)), Image.LANCZOS) for f, _ in raw]
    pos = (1920 - round(right*s), 1080 - round(bot*s))
    return frames, raw[0][1], pos

def composite(src, ass, out, chat, cards, memes, avatar):
    total = int(dur(src) * FPS)
    frames, step, av_pos = avatar
    pending, shown, t_next = [], [], 0.0
    gaps = [1.2, 2.1, 1.6, 2.6, 1.4]
    for i, m in enumerate(chat):
        pending.append((t_next, message(m))); t_next += gaps[i % len(gaps)]
    if t_next < total / FPS - 3:
        sys.exit(f"FAIL: chat runs out at {t_next:.0f}s, main is {total/FPS:.0f}s. Add messages")
    dec = sp.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf",
        f"scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:-1:-1,fps={FPS}",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE)
    enc = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", "1920x1080", "-r", str(FPS), "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a",
        "-vf", f"ass={ass}", *ENC, out], stdin=sp.PIPE)
    start, n = time.time(), 0
    while True:
        raw = dec.stdout.read(1920*1080*3)
        if len(raw) < 1920*1080*3: break
        t = n / FPS
        im = Image.frombytes("RGB", (1920, 1080), raw)
        while pending and pending[0][0] <= t: shown.append(pending.pop(0))
        shown = shown[-12:]
        layer = chat_layer(t, shown); im.paste(layer, CHAT[:2], layer)
        for a, b, pic in memes:
            if a <= t < b:
                im.paste(pic, (MEME[0] + (MEME[2]-pic.width)//2, MEME[1] + (MEME[3]-pic.height)//2), pic)
        for a, b, pic in cards:
            if a <= t < b:
                c = fade(pic, t, a, b); im.paste(c, CARD[:2], c)
        av = frames[int(t / step) % len(frames)]; im.paste(av, av_pos, av)
        enc.stdin.write(im.tobytes()); n += 1
        if n % (FPS*10) == 0:
            left = (time.time()-start) / n * (total-n)
            print(f"main {n}/{total}  ETA {clock(left)}", flush=True)
    enc.stdin.close()
    if dec.wait() or enc.wait(): sys.exit("FAIL: main composite")

# ---------- audio mix, main only ----------
def mix(video, out, music, sfx, mutes, work):
    d = dur(video)
    lst = f"{work}/bed.txt"
    open(lst, "w").write("".join(f"file '{os.path.abspath(m)}'\n" for m in music))
    if sum(map(dur, music)) < d: sys.exit("FAIL: music bed shorter than main, add pieces")
    for m in music:
        if proof.volume(m)[1] > -11: sys.exit(f"FAIL: {m} is not bed ready (max above -11 dB)")
    mute = "".join(f",volume=0:enable='between(t,{a},{b})'" for a, b in mutes)
    args = ["-i", video, "-f", "concat", "-safe", "0", "-i", lst]
    g = [f"[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000{mute}[vox]",
         f"[1:a]aresample=48000,atrim=0:{d}[bed]"]
    tags = "[vox][bed]"
    for i, (t, path) in enumerate(sfx):
        args += ["-i", path]
        g.append(f"[{i+2}:a]aresample=48000,adelay={int(t*1000)}:all=1[s{i}]"); tags += f"[s{i}]"
    g.append(f"{tags}amix=inputs={len(sfx)+2}:duration=first:normalize=0,alimiter=limit=0.84:level=false[a]")
    run(*args, "-filter_complex", ";".join(g), "-map", "0:v", "-map", "[a]", "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", out)

# ---------- empty screen rule ----------
def gaps(items, total):
    """stretches of main with no meme and no pop card (chat, avatar, subtitles do not count)"""
    out, cur = [], 0.0
    for a, b in sorted((x[0], x[1]) for x in items):
        if a > cur: out.append((cur, a))
        cur = max(cur, b)
    if total > cur: out.append((cur, total))
    return out

# ---------- end card sounds ----------
END_SOUNDS = [("end-video-stinger", 0.0), ("subscribe-swoosh", 1.8), ("fanfare", 2.5)]

def end_mix(clip, out, repo, sounds):
    args, g, tags = ["-i", clip], [], "[0:a]"
    for i, (name, t) in enumerate(sounds):
        args += ["-i", f"{repo}/sounds/{name}-low.wav"]
        g.append(f"[{i+1}:a]aresample=48000,adelay={int(t*1000)}:all=1[s{i}]"); tags += f"[s{i}]"
    g.append(f"{tags}amix=inputs={len(sounds)+1}:duration=first:normalize=0,alimiter=limit=0.84:level=false[a]")
    run(*args, "-filter_complex", ";".join(g), "-map", "0:v", "-map", "[a]", "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", out)

# ---------- final order ----------
def concat(parts, out):
    args, g = [], []
    target = proof.lufs(dict(parts)["main"])          # every segment matched to main
    for i, (name, p) in enumerate(parts):
        d = dur(p); args += ["-i", p]
        gain = 0 if name == "main" else max(-20, min(20, target - proof.lufs(p)))
        af = f"volume={gain}dB,alimiter=limit=0.84:level=false,"
        g.append(f"[{i}:v]scale=1920:1080:flags=lanczos:force_original_aspect_ratio=decrease,"
                 f"pad=1920:1080:-1:-1,setsar=1,fps=60,format=yuv420p,"
                 f"fade=t=in:d=0.2,fade=t=out:st={d-0.2}:d=0.2[v{i}]")
        g.append(f"[{i}:a]{af}aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{d},"
                 f"afade=t=in:d=0.2,afade=t=out:st={d-0.2}:d=0.2[a{i}]")
    g.append("".join(f"[v{i}][a{i}]" for i in range(len(parts))) + f"concat=n={len(parts)}:v=1:a=1[v][a]")
    run(*args, "-filter_complex", ";".join(g), "-map", "[v]", "-map", "[a]", *ENC, "-movflags", "+faststart", out)

def main(job_path, out):
    job = json.load(open(job_path))
    base = os.path.dirname(os.path.abspath(job_path))
    p = lambda x: os.path.join(base, x)
    work = tempfile.mkdtemp(prefix="build_")
    repo = f"{work}/repo"
    sp.run(["git", "clone", "-q", "--depth", "1", REPO_URL, repo], check=True)
    print("cache commit", sp.check_output(["git", "-C", repo, "log", "-1", "--format=%h"]).decode().strip())
    for k in ("source", "words", "chat", "cards", "memes", "summary", "music"):
        if not job.get(k): sys.exit(f"FAIL: job is missing {k}")
    src = p(job["source"])

    print("hook", clock(0))
    hook = f"{work}/hook.mp4"
    px, py = job.get("poster", [768, 540])
    sp.run([sys.executable, f"{HERE}/hook_zoom.py", src, hook, str(px), str(py)], check=True)
    sp.run([sys.executable, f"{HERE}/shake_check.py", src, str(px), str(py)], check=True,
           stdout=open(f"{work}/shake.txt", "w"))

    print("silence cut", clock(0))
    lo, hi = job.get("main_range", [0, dur(src)])
    keep = cut_list(src, lo, hi, work)
    cut = f"{work}/cut.mp4"; cut_main(src, keep, cut)

    words = [(w["w"], remap(w["s"], keep), remap(w["e"], keep))
             for w in json.load(open(p(job["words"]))) if inside((w["s"]+w["e"])/2, keep)]
    ass = f"{work}/main.ass"; write_ass(words, ass)

    def timed(t, label):
        if not inside(t, keep): sys.exit(f"FAIL: {label} at {t}s falls in a cut or outside main")
        return remap(t, keep)
    cards = [(timed(c["t"], "card"), timed(c["t"], "card") + 3.5, card(c)) for c in json.load(open(p(job["cards"])))]
    memes = []
    for m in json.load(open(p(job["memes"]))):
        pic = Image.open(f"{repo}/memes/{m['file']}").convert("RGBA")
        k = min(MEME[2]/pic.width, MEME[3]/pic.height)
        a = timed(m["t"], "meme")
        memes.append((a, a + 2.5, pic.resize((int(pic.width*k), int(pic.height*k)), Image.LANCZOS)))
    for name, items in (("meme", memes), ("card", cards)):
        ordered = sorted(items, key=lambda x: x[0])
        for x, y in zip(ordered, ordered[1:]):
            if y[0] < x[1]: sys.exit(f"FAIL: two {name}s collide at main {y[0]:.1f}s")

    limit, length = job.get("max_gap", 3.0), dur(cut)
    empty = gaps(memes + cards, length)
    longest = max((b - a for a, b in empty), default=0.0)
    bad_gaps = [f"{a:.1f} to {b:.1f}" for a, b in empty if b - a > limit + 0.01]
    if bad_gaps:
        sys.exit(f"FAIL: screen empty over {limit}s at main seconds: " + ", ".join(bad_gaps))

    print("main", clock(0))
    comp = f"{work}/comp.mp4"
    composite(cut, ass, comp, json.load(open(p(job["chat"]))), cards, memes,
              avatar_frames(f"{repo}/avatar/sway.webp"))

    snd = lambda n: f"{repo}/sounds/{n}-low.wav"
    sfx, mutes = [], []
    bad = {w.lower() for w in job.get("real_bad", [])}
    semi = {w.lower() for w in job.get("semi_bad", [])}
    never = {"shit", "bullshit", "shitty"}
    for w, s, e in words:
        k = w.lower().strip(".,!?\"'")
        if k in never: continue
        if k in bad: mutes.append((s, e)); sfx.append((s, snd("dolphin-censor")))
        elif k in semi: sfx.append((s, snd("duck-quack-semi-bad")))
    sfx += [(timed(x["t"], "sound"), snd(x["name"])) for x in job.get("sounds", [])]
    main_mp4 = f"{work}/main.mp4"
    mix(comp, main_mp4, [p(m) for m in job["music"]], sfx, mutes, work)

    print("join", clock(0))
    end_mp4 = f"{work}/end.mp4"
    end_mix(f"{repo}/endcard/thanks-like-subscribe.mp4", end_mp4, repo, job.get("end_sounds", END_SOUNDS))
    parts = [("hook", hook), ("intro", f"{repo}/intro/intro.mp4"), ("main", main_mp4),
             ("summary", p(job["summary"])), ("brought", f"{repo}/endcard/brought-to-you-by.mp4"),
             ("commercial", f"{repo}/commercials/commercial-{1 if job['episode'] % 2 else 2}.mp4"),
             ("end", end_mp4)]
    temp = out + ".unverified.mp4"
    concat(parts, temp)
    ok = proof.gate(temp, [(n, dur(x)) for n, x in parts], out + ".proof",
                    f"{HERE}/hook_zoom.py", f"{work}/shake.txt")
    with open(f"{out}.proof/proof.txt", "a") as f:
        f.write(f"PASS longest empty screen {longest:.2f}s (limit {limit})\n")
    if not ok: sys.exit(f"NO SHOW. See {out}.proof/proof.txt  (work: {work})")
    os.replace(temp, out)
    print("PASS", out, clock(0))

if __name__ == "__main__":
    main(*sys.argv[1:3])
