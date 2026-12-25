# Video Workflow — 3 Parts

Repository, one place, updated link every time:
https://github.com/MuseAiBot/MuseAi-Video-Cache-Workflow

Law: save GitHub before and after every action. 100% everything here.
End of day, one Google Drive folder backup. No scattered pieces.
No live chat information in this repository. Never publish. Draft only.

---

# Part 1 — Building Process

Do this before building anything. Save this plan to GitHub first.

1. Find the podcast/video source first. One podcast at a time, one episode at a time, proven before the next.
2. Transcript first, word timestamps. Worker watches the full source.
3. List everything: topics, episode map, hook line, silence gaps, meme moments, card moments, sound triggers.
4. Detailed plan only the current episode. No detailed plans ahead, so work does not get lost.
5. Inventory every cache piece needed from this repository only: avatar, lights/snow, intro, hook zoom preset, pop cards, subtitles, memes, sounds, music, summary, commercial, end card, motion graphics, tools.
6. Missing piece = named blocker in the plan. Never improvise, never substitute new cache, never fetch a replacement without Git-FED order.
7. Every download, cache piece, and action is stored in this repository automatically, same run, with name, source, bytes, and hash in the index.
8. Meme plan: name, exact timestamp, trigger quote, why/context for every meme before encode. Plain memes only, no effects, one at a time, never over a pop card, funny/context exact line first. Empty or below-minimum schedule rejected before encode.
9. Sound plan: every trigger sound listed with timestamp and reason before encode. Sounds low, never louder than voice.
10. Commercial plan: odd episode `commercials/commercial-1.mp4`, even episode `commercials/commercial-2.mp4`, unless Git-FED orders otherwise.
11. Save plan, checklist, and missing list to GitHub. Send updated repository link. Then build.

Building process output: episode plan file in this repository, exact cache index, meme list, sound list, missing blockers, proof checklist.

---

# Part 2 — Video Editing Flow

Read Part 1 plan and this flow, then follow step by step. Do not skip.

1. Raw source only. One topic per episode. Title, thumbnail, and topic match.
2. Hook first: strongest speech line, black-and-white zoom, no chat in hook.
3. Real intro next: `intro/intro.mp4` (2425431 bytes, preset `presets/INTRO-PRESET.md`). Never recreate a substitute intro. No live chat in hook or intro, music silent in hook and intro.
4. Main commentary: remove long silence, keep speech natural.
5. Avatar main segment: `avatar/avatar-loop.mov` from exact transparent cutout `avatar/avatar-cutout.png` (2666433 bytes, preset `presets/AVATAR-PRESET.md`), bottom-right, no background, 300px tall at 1080p, fake-flip sway, never covering subtitles. Lights/snow overlay when in flow.
6. Subtitles main only, bottom, current word highlighted, never clipped.
7. Screen never empty in main: plain meme and pop card rotation, visual event every 8-10 seconds, max empty gap 3 seconds.
8. Memes plain as-is: no zoom, pan, push-in, filter, or animation. Center, bigger, topic/trigger matched.
9. Pop cards separate from memes, never simultaneous with a meme.
10. Fading transitions audio and video at every boundary. Nothing abrupt.
11. Music under main commentary only, volume 0.015 reference. Music ends when commentary ends. No music in summary, commercial, or end card.
12. Summary segment after main: text summary, no grade, no score, no letter, no percentage.
13. Commercial after summary: odd episode `commercials/commercial-1.mp4` (4277857 bytes, 15.023 seconds), even episode `commercials/commercial-2.mp4` (5088511 bytes, 10.000 seconds), preset `presets/COMMERCIAL-PRESET.md`. Fades in and out, music never through ad.
14. End subscribe card `endcard/subscribe-card.mp4` (14219856 bytes, preset `presets/ENDCARD-PRESET.md`) last piece after official ending, future videos. Old Subscribe by Meta baked card removed.
15. End sounds low: fanfare and subscribe chime reference below, fade last 2 seconds.
16. 1920x1080. No color correction, no B-roll unless Git-FED orders it.
17. Save build script, inputs index, output receipt, contact frames, and sound numbers to GitHub after build. Send updated repository link.

## Future reference — sounds, dolphin gate, music, subscribe

Reference from prior flow, for Git-FED approval in the new system. Nothing here is downloaded or used until the exact sound is in this repository index.

- Dolphin gate: dolphin censor only for really bad words, lowered super low. Semi-bad/rude words get duck quack. Shit, bullshit, shitty are never censored, no duck, no dolphin.
- Confirm/select blip: choice or verdict moment, low.
- Crowd gasp: shocking moment, low.
- Drum roll: monumental lead-in, low.
- Gotcha: caught/captured moment, low.
- Bruh: are-you-serious moment, low.
- End stinger: end card, low.
- Music: background bed volume 0.015, main commentary only, silent hook/intro, ends at commentary end.
- Subscribe: subscribe chime plus FF victory fanfare at outro/end card, low, fade last 2 seconds. Duplicate subscribe GIF swoosh is a super minor issue, report it, do not block.
- Every sound: low, never louder than voice, cached in this repository, indexed with trigger rule before use. Cache updates only, never replace a sound silently.

## Suggestions — pending Git-FED approval, not adopted

- Sound index file per sound: trigger, volume, duration, hash, last used episode.
- Dolphin/duck word list stored as one reviewed list in this repository, changes dated, never trimmed silently.
- Music bed stored once with rights/source note; if over GitHub 100 MB file limit, Git-FED decides LFS, Releases, or Drive link with index here.
- Subscribe moment fixed one place in flow: end card only, chime plus fanfare, no second subscribe card.
- Daily reference study: pick one channel video, download, study exact flow, practice copy, report differences. Only on Git-FED schedule order.

---

# Part 3 — Review, Check, Verify, Report

Do this after every build. Save report to GitHub, send updated repository link.

1. Verify every Part 1 plan item came to fruition. Anything that did not is named, with why.
2. Verify every Part 2 flow step was followed. Every step not followed is named, with why.
3. Sound check whole file: levels at hook, intro, main, middle, end, summary, commercial, end card. Mean, max, longest silence, threshold stated. Silence over 2 seconds = fail. No upload until pass.
4. Frame proof: hook, intro, main, meme, card, subtitles, avatar, summary, commercial, end card frames checked visually.
5. Meme report: every meme name, timestamp, why/context, trigger quote, count, rate per minute, everything missed.
6. Sound report: every sound name, timestamp, trigger, volume, everything missed.
7. Cache proof: exact repository path, bytes, and hash for every piece used. Anything improvised or not in this repository = fail, named.
8. Issues format, importance each: 1 Big deal fix now, 2 Medium fix next, 3 Small fix later.
9. Report includes have / do-not-have list, missing pieces, blockers, and exact next fix.
10. Worker claims verified personally before done. Words are not proof: file, bytes, duration, frames, scanner numbers, repository link.
11. Test means stop after each one and show it. Go means finish batch without skipping the one-episode gate.
12. Save report, frames, and receipt to GitHub after review. Send updated repository link every time.

Review output: report file in this repository with pass/fail per gate, every issue, every missed item, and what in the building process did not come to fruition.

## Exact flow from videos, study again
1. Black-and-white hook smooth slow push-in, 7680 upscale before zoompan, no shake, vignette, 5 seconds main point marked transcript.
2. Intro never change or edit.
3. Main: avatar 300px, like check transparent bots only thoughts from transcript, thick Adobe pop-up subtitles words pop in one by one current word yellow, memes, pop cards, no pink effect, lights removed.
4. AI SUMMARY card black gold border title 3 lines stats thought box avatar bottom-left, raw Streamlabs summary audio over card.
5. THIS VIDEO IS BROUGHT TO YOU BY black card cut piece never change or edit.
6. Commercial never change or edit.
7. Thanks for watching Like Subscribe end cut piece full length never change or edit.
Builder deletes old normalized cache and builds new daily, never uses old cache. Asset cache never deleted. All builders and workers replaced daily, delete old builders, build new daily, no old cache.
