# 60s Test Report

## Review, check, verify
- Source: Drive recording given by Git-FED, 4061.233s, 166679135 bytes, 1920x1080. Nothing added to Drive.
- Transcript first 240s, 31 segments. Hook marked in transcript 112.98s, main 53.28-75.54s Black Clover S2 Ep10.
- Output test60.mp4: 62.455s, 23408726 bytes, sha256 d0d9d255284493babe70a4fb5507a10ba92449d3c46dd5bb6ebd93511e73b878
- Parts: hook 5.0s, intro 10.1s, main 22.3s, summary 5.033s, commercial-2 10.0s, end 10.0s.
- Audio optimization: loudnorm -16 LUFS target every part. Whole file mean -17.7dB, max -1.2dB. Longest silence 0.836s at -45dB threshold. No silence over 2 seconds.
- Contact sheet proof: contact-sheet.jpg, frames 2/10/20/27/35/40/47/57s.
- Cache saved for faster next build: normalized intro, commercial-2, end segments in cache/normalized/, builder reuses them (CACHE REUSE) and saves new ones (CACHE SAVE LOCAL + save_cache_github).
- Builder: tools/builder.py, all flow, presets in docstring, sound triggers, meme placements, like check, subtitles last word yellow, avatar loop 300px, lights, pop card.

## Issues
- 1 Big deal fix now: none in final render. Fixed during test: zoompan frame explosion, loop inputs never ending, mono intro breaking concat audio, silence-removed audio desync.
- 2 Medium fix next: lights pink wash too strong; summary is test text card, full build needs raw Streamlabs summary from Git-FED; end card first 10s only in 60s test, full build never change or edit; total 62.455s not exactly 60; no music bed in repo yet so main has no super low music; no trigger sounds fired in this main segment, end stinger plus subscribe swoosh only.
- 3 Small fix later: hard concat boundaries, no fades; meme choice context matched loosely; like check text small.

## Not come to fruition
- Raw Streamlabs summary: not in source as separate segment, named blocker.
- Music bed: music/ empty in repository, named blocker, never improvised.
- No publish. Stop after test, show proof.
