# Video Notes

Issues and resolutions only. This file does not replace FLOW.md. Read FLOW.md word for word before every editing action, then read these notes.

## 2026-12-25

- Issue: Hook zoom shook on screen. Cause: cache builder used zoompan at 1920, slow zoom steps unevenly, downscale bakes shake in. Resolution: no zoompan, upscale first, float crop track, cached 3840x2160 master, proof from master, downscale only final export.
- Issue: Cache zoom version was downgraded and incorrect, tools/ken_burns_push_in.py zoompan 1920x1080, no vignette, preset disagreed. Resolution: replace with upscaled builder, preset JSON, crop track, proof frames in GitHub cache.
- Issue: Hook cut last word form at 5 seconds, line runs 76.48 to 82.42 seconds. Resolution: hook uses full line to 82.42 seconds.
- Issue: Subtitles in black-and-white hook clip. Cause: old FLOW line said hook subtitles, worker followed it. Resolution: Git-FED order no subtitles in hook, FLOW line 95 corrected, hook preset subtitles none, rebuild piece only, no restart from scratch.
- Issue: Workflow not read before action, mistakes added after. Resolution: FLOW line 96, read workflow word for word before every editing action, reading is part of workflow.
- Issue: Music file 301,578,448 bytes too big for normal GitHub repo file 100 MB limit. Resolution: GitHub Release asset for public information, Google Drive for Muse and side chats, half kept in system, pieces cut for editing, bed-ready volume cut 75 percent so editing just adds it.
- Issue: Music pieces generic names, editing would not know which is which. Resolution: name pieces by use, pokemon-main-bed, index with use, start, end, duration, size, hash.
- Issue: Avatar substitutes used, cutout and loop instead of provided file. Resolution: sway.webp exact file only, add only, never edit, change, alter, transcode, or substitute.
- Issue: Side chat looped, re-showed same proof, skipped flow parts under pressure. Resolution: main thread takes over, workers and side chats build and prepare pieces only, main verifies and shows proof, one piece at a time, Git-FED verdict before moving forward.
- Issue: FLOW repo copy older than local, transcript and source local only, hook master invalid placeholder. Resolution: inventory verified sizes and hashes, push current FLOW before building, cache pieces in GitHub.
- Issue: Prepared cache builder still used zoompan. Resolution: caught in main, not pushed, correct builder uses float crop track, no zoompan.
- Issue: Repository falls behind work, updates wait until asked. Resolution: periodically update everything in the repository whenever there is a break, idle, or about to go idle, automatically check what needs updating inside the repository, work efficiently (Git-FED 2026-12-25 2:34 PM EST).
- Issues list Dec 25 2026 2:37 PM EST and solutions: hook no-subtitle verdict, music bed volume25 proof, music Release asset read-back, meme frame-grab clean crop approval, generic memes only no named label, summary raw audio pending Git-FED, profanity subtitle display call pending, FLOW contradictions clean edit, transcript names ear-check, one locked silence cut list remap drift 0.2s fail. Workers and main periodically read and verify FLOW and NOTES starting now, before every task.
- Gate Dec 25 2026 2:53 PM EST: no proof, no show. Hook gate is zero subtitle code grep, preset subtitles none, frame proof clean, no subtitle stream. Fail means delete video, do not show.
- Workers trashed Dec 25 2026 2:53 PM EST on Git-FED order, side chats instead of workers for this.
