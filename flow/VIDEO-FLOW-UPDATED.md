# Video Flow — updated

## Build attack plan
- Remove silence first. No silence over 2 seconds anywhere.
- Transcript first. Mark sounds, memes, cards, and live-check thoughts on the transcript.
- All thoughts come from the build transcript, never random.
- Presets everything. Inserted/user-given/repo pieces are used as-is; do not regenerate what is already there.
- Workers one at a time. Read this flow before every action.
- Captions/subtitles ready before build. Meme placements and needed memes ready before build, saved for later reuse.
- Live-check chat ready before build.
- Always finish full episodes unless told otherwise.
- New changes get new workers/builders: delete the old builder, build brand-new, tell the new builder the change.
- Muse5 never caches or uploads cache. Repo cache is existing source, used exactly as-is.
- Cache home: https://github.com/MuseAiBot/MuseAi-Video-Cache-Workflow — GitHub only, nothing scattered, asset cache never deleted, deletions approved or held.
- ETA answer is a time. No dates at the top.

## Order
1. Black-and-white hook first, always. Main point/best part from marked transcript, longer than 5 seconds, smooth slow push-in, 7680x4320 upscale before zoom, no shake, vignette, fade in and fade out, no subtitles, no live check.
2. Intro, never change or edit. Subscribe gif after the comedy Git-FED intro with the Deep Whoosh swoosh.
3. Main commentary.
4. AI SUMMARY card: black with gold border, title, 3 lines, counted stats only (never invent numbers or a grade), thought box, summary audio over the card.
5. THIS VIDEO IS BROUGHT TO YOU BY black card, cut piece, never change or edit.
6. Commercial, never change or edit.
7. End screen supplied by Git-FED, full 20 seconds, never change or edit: THANKS FOR WATCHING, WATCH NEXT and KEEP WATCHING boxes left, SUBSCRIBE Fedpromptly right, ticker top, avatar bottom center. File: workspace/user/media_library/video/5b/5b6abde0f7123070e4c419bf7b91fb5f09593cfed4dff9b6213d8b20ca97c5c2.mp4

## Main
- Avatar: Git-FED's sway.webp only, provided, never edit or create, never Muse trash/repo cutout. A little smaller than 300px, about 240-250px, right side under the live check, a little off the right wall (about 40-60px breathing room), touching the bottom of the screen with no gap. Half-flip sway, width 100% to 55% and back over 4 seconds, never full flip, never mirror, never dancing, no angles.
- Live check: streamer live-chat style, right column x1477-1920 y138-692 at 1920x1080, 100% transparent background, no divider line, header and messages one connected piece, first message directly below the header, fills down then scrolls up, new message flies in at the bottom every 1-3 seconds, older messages move up and the top leaves. Each bot badge and name in the bot color, message white, never all white. Thoughts pre-texted from the transcript.
- Pop-up cards: left side, square shape, about 440, lower, rounded translucent card, colored icon, title and sub line, fade in and out. Thoughts from the transcript only.
- Subtitles that pop: Adobe thick pop-up style, words build/pop in one by one, exactly one current word yellow and the previous word back to white, whole line pops with overshoot then settles, condensed bold about 72-80px, thick black outline, no black box, bottom center, clear of avatar/live check/cards/memes. No subtitles on hook, intro, summary, brought-to-you-by, commercial, or end screen.
- Memes: pop cards, context from the transcript, saved for reuse, no repeats back to back.
- No pink effect, lights removed, no face zooming, simple, cut corners.
- Only use what Git-FED gives or what is in the repo. New videos, new topic, start from scratch each time.

## Ending timing — music and video end at the right time
- Everything besides music ends before the AI SUMMARY: live check, avatar, cards, memes, and subtitles are all off at the summary.
- Voice stops and fades away before the AI SUMMARY.
- Music fades away before the AI SUMMARY as well.
- Voice and music fade away together into the summary, ending right when the summary starts. No abrupt cut, no silence over 2 seconds, summary audio starts clean after the fade.
- Summary, brought-to-you-by, commercial, and end screen stay clean: no live check, avatar overlay, cards, memes, or subtitles on them.

## Music and sounds
- Music: Pokemon bed, silent intro, super low under the voice in main only, lowered further Dec 25, fades away before the AI SUMMARY, off summary/ad/end.
- Sounds from Git-FED's links only. Semi-bad: duck. Serious: bruh. Caught: gotcha. Monumental: drum roll. Shocking: crowd gasp. Real bad: dolphin lowered. End: stinger and Deep Whoosh swoosh FW82gDo5orM. Repo subscribe-swoosh is banned, never use it.
- Shit, bullshit, shitty: never censored.
- One loudness target. Nothing louder than the voice. No volume jumps.

## Workers
- All builders and workers replaced daily and on every change or mistake: delete the old, build new, no old normalized cache.
- Workers: automated repetitive work only, communicative, ETA and progress.
- Muse3: custom/new jobs. Workers only take a task after Muse3 finished it and Git-FED approved it.
- More than one builder: extra builders help the first builder's sole task.
- Review, check, verify, report: frame proof, subtitle pop proof, music/voice loudness and fade timing proof, avatar size/position proof, end-screen timestamps, silence check. No proof, no show.

## Canonical status
- Episode 1 was called "looking outstanding" Dec 25. This updated flow becomes canonical only if Git-FED approves the fixed new test. Not canonical yet.
- Subtitle timing: follow the voice, not the transcript segments. Use word timestamps (transcript-chat-everything-2026-12-23.zip transcript.json) remapped through the locked silence cut list. Never spread words evenly across a transcript segment.
- Builder zip given Dec 25 16:41 EST: workspace/user/files/video_builder.zip (assemble.py, proof.py, hook_zoom.py, shake_check.py, job.example.json). Use as base for next episode builder, updated to this flow first: avatar 250px off right wall, lower music, voice+music fade before summary, user end screen, Deep Whoosh not subscribe-swoosh, word-timestamp subtitles, memes in job file.
- AI SUMMARY audio: keep what Muse5 did, replay what Git-FED said in the beginning at the end over the summary card, voice lowered cut in half (volume 0.5). No TTS. User Dec 25 16:45 EST: "what you did was smart, you added what i said in the beginning in the end, keep what you did, just lower the voice in the summary cut in half."
- AI SUMMARY voice, clarified so no one gets confused: it is just a lowered-volume copy of the black-and-white hook voice clip, replayed over the AI SUMMARY card at half volume (0.5). Not TTS, not a new recording, not summary narration. Keep it how it is, only lower the AI summary voice.
