# Transcription Flow

Basic flow for every new podcast/video. Confirm before building. Each item its own separate .md. Map first, no render until the user approves the map. Each new podcast recording starts at Episode 1.

## Order

1. **Confirm** — what the recording is, numbering, source. One short line, wait for go.
2. **Word timestamps** — transcribe with word-level timestamps. Subtitles follow the voice, never spread words evenly across a transcript segment.
3. **Transcript** — full text with timestamps.
4. **Segments** — segment list with start/end.
5. **Silence map** — before plan. Every silence over 2s, raw timestamps, cut list, total removed, post-cut duration. All later timestamps remap through the cut list. No silence over 2 seconds anywhere in the final.
6. **Episodes / hooks / titles / summary** — episodes by topic with raw start/end, hook = best line exact quote + timestamp, 2 runner-ups each, draft titles, summary stats counted only (never invented), takeaways. Summary audio is a lowered-volume copy of the hook voice, never TTS/synthesized.
7. **Meme placement** — exact file at each timestamp with trigger quote, count and per-minute rate, 0 pop-card collisions, borderless uncropped, hard in/out, no effect. Name gaps honestly where no meme matches.
8. **Pop-up cards** — from the transcript only, never random.
9. **Live check** — messages pre-written from transcript lines, anchored at/after the source line.
10. **Sound map** — profanity never censored, reaction triggers with timestamps, music bed start/stop per episode, nothing louder than voice.
11. **Pre-subtitling** — chunks max 4 words, breaks at silences, word timestamps remapped through the silence cut list, continuous, no disappearing.
12. **Contact sheet proof** — labeled frames at topic moments, checked by eye, topics match the transcript.
13. **Verification** — counts checked, collisions checked, blockers named plainly, not hidden.
14. **Production map** — master map tying every item together per episode.
15. **Zip** — all .md files zipped together.

## Rules

- Map first. No render made from the map until the user approves.
- Confirm before building: what it is, numbering, source.
- New podcast recording = Episode 1.
- Thoughts, cards, memes, sounds, live check all come from the transcript, never random.
- Blockers named in the map, not hidden.
- Draft only until approved.
