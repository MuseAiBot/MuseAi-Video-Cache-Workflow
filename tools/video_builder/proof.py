#!/usr/bin/env python3
"""Proof gate. usage: proof.py FINAL.mp4 sections.json OUTDIR hook_zoom.py shake.txt"""
import json, os, re, subprocess as sp, sys
from PIL import Image, ImageDraw

def ff(path, af, ss=None, t=None):
    cmd = ["ffmpeg", "-hide_banner", "-nostats"]
    if ss is not None: cmd += ["-ss", str(ss)]
    if t is not None: cmd += ["-t", str(t)]
    return sp.run(cmd + ["-i", path, "-vn", "-af", af, "-f", "null", "-"],
                  capture_output=True, text=True, check=True).stderr

def volume(path, ss=None, t=None):
    log = ff(path, "volumedetect", ss, t)
    return tuple(float(re.search(k + r": (-?[\d.]+|-inf)", log).group(1)) for k in ("mean_volume", "max_volume"))

def lufs(path, ss=None, t=None):
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", ff(path, "ebur128", ss, t))[-1])

def silences(path, db, mind, ss=None, t=None):
    log = ff(path, f"silencedetect=n={db}dB:d={mind}", ss, t)
    s = [max(0.0, float(x)) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    e = [float(x) for x in re.findall(r"silence_end: (-?[\d.]+)", log)]
    if len(e) < len(s):                               # silent to the very end
        total = float(t) if t is not None else float(sp.check_output(["ffprobe", "-v", "error",
            "-show_entries", "format=duration", "-of", "csv=p=0", path]))
        e.append(total)
    return list(zip(s, e))

def gate(video, sections, outdir, hook_code, shake_txt):
    os.makedirs(outdir, exist_ok=True)
    rows, fails = [], []
    def check(ok, text):
        rows.append(("PASS " if ok else "FAIL ") + text)
        if not ok: fails.append(text)

    info = json.loads(sp.check_output(["ffprobe", "-v", "error", "-show_streams",
        "-show_format", "-of", "json", video]))
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    total, want = float(info["format"]["duration"]), sum(d for _, d in sections)
    check((v["width"], v["height"]) == (1920, 1080), f"resolution {v['width']}x{v['height']}")
    check(v["r_frame_rate"] == "60/1", f"fps {v['r_frame_rate']}")
    check(abs(total - want) < 0.25, f"duration {total:.2f}s expected {want:.2f}s")
    check(int(info["format"]["size"]) > 0, f"size {info['format']['size']} bytes")
    check(not any(s["codec_type"] == "subtitle" for s in info["streams"]), "no subtitle stream")

    mean, peak = volume(video)
    sil = silences(video, -50, 0.5)
    longest = max((e - s for s, e in sil), default=0.0)
    check(peak <= -0.5, f"whole mean {mean} dB max {peak} dB")
    check(longest <= 2.0, f"longest silence {longest:.2f}s (limit 2.0)")

    start, levels, loud, shots = 0.0, {}, {}, []
    for name, d in sections:
        levels[name] = volume(video, start, d)
        loud[name] = lufs(video, start, d)
        rows.append(f"INFO {name}: {start:.2f} to {start+d:.2f}  mean {levels[name][0]}  max {levels[name][1]}  LUFS {loud[name]}")
        fracs = (0.1, 0.5, 0.9) if name in ("hook", "main") else (0.5,)
        for f in fracs:
            png = f"{outdir}/{len(shots):02d}_{name}.png"
            sp.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start + d*f), "-i", video,
                    "-frames:v", "1", png], check=True)
            shots.append((name, png))
        start += d
    check(loud["commercial"] <= loud["main"] + 1, f"commercial {loud['commercial']} LUFS, main {loud['main']} (limit +1)")

    hits = re.findall(r"ass=|subtitles=|drawtext|ImageDraw", open(hook_code).read())
    check(not hits, f"hook subtitle code hits {len(hits)}")
    shake = open(shake_txt).read().strip()
    check(shake.endswith("PASS"), "shake: " + shake.replace("\n", " "))

    sheet = Image.new("RGB", (1920, 360 * ((len(shots) + 2) // 3)))
    for i, (name, png) in enumerate(shots):
        cell = Image.open(png).resize((640, 360))
        ImageDraw.Draw(cell).text((8, 8), name, fill="yellow")
        sheet.paste(cell, (i % 3 * 640, i // 3 * 360))
    sheet.save(f"{outdir}/contact_sheet.jpg", quality=88)

    rows.append("VERDICT " + ("FAIL" if fails else "PASS"))
    open(f"{outdir}/proof.txt", "w").write("\n".join(rows) + "\n")
    print("\n".join(rows))
    return not fails

if __name__ == "__main__":
    video, sj, outdir, code, shake = sys.argv[1:6]
    sys.exit(0 if gate(video, json.load(open(sj)), outdir, code, shake) else 1)
