# RESTART LIST — everything needed to start from zero — 2026-12-24

For Git-FED approval. NO downloads, NO repo creation, NO rebuilding until this list
is shown to Git-FED and he approves the exact ONE place.
Companion: CACHE-DELETE-CHECKLIST-2026-12-24.md (47 locations being deleted).

## Future rule (Git-FED Dec 24 2026)
- Every download / cache / action is stored on GitHub automatically, in ONE place.
- Do NOT create that place/repo until Git-FED approves the exact one place.
- Nothing is downloaded until this list is shown to Git-FED.

## Source key
- UPLOAD = only Git-FED has it, he must upload it (cannot be rebuilt/downloaded)
- DOWNLOAD = Muse re-downloads from a public/known source, on Git-FED order
- BUILD = Muse rebuilds from scratch (code/render) once inputs exist
- DECIDE = Git-FED must pick/spec before anything happens

## 1. Repository — the ONE place
- [ ] DECIDE: exact GitHub account + repo name for the single store (all cache, memes, sounds, flow doc, episode assets). MuseAi-YouTube-Editor (GitHub + GitLab) and muse-old-video-cache (GitLab) are being deleted, so the new place is a fresh decision.
- [ ] BUILD after approval: create repo, folder layout (memes/ sounds/ avatar/ lights/ commercials/ endcard/ chat/ cards/ subtitles/ intro/ summary/ music/ flow/ podcasts/), README index, automatic store-on-every-download/action rule written in repo + workflow.
- Size warning: GitHub file limit 100 MB/file; raw/finished podcast videos (100-340 MB each) cannot live in a normal repo. DECIDE: Git LFS, GitHub Releases, or videos stay Drive with repo holding everything else + links. This must be settled before the repo is created.

## 2. Podcasts — raw + finished (all deleted)
- [ ] UPLOAD: ALL raw podcast recordings, every podcast/episode. These cannot be re-downloaded or rebuilt. Without Git-FED re-upload, finished episodes cannot be remade. List needed from Git-FED: which podcasts/episodes, file format, where he will upload from.
- [ ] BUILD: finished episodes rebuilt from raw, one podcast at a time, one episode proven before the next (sound check numbers, memes, chat, cards, subtitles per new flow).
- [ ] BUILD: transcripts regenerated from raw audio (Whisper), titling/SEO per episode, Draft only, Git-FED publishes.
- [ ] DECIDE: episode plans/priorities — which podcast is first after restart.

## 3. Memes — everything
Deleted baseline: Drive playable 141 mp4/163,912,734 B, silent 77/6,791,586 B,
images 246/24,520,400 B; local 434 media/124,532,289 B across 7 folders.
- [ ] DECIDE: meme set spec — how many, playable full-screen vs silent vs images, naming.
- [ ] DOWNLOAD/BUILD: re-obtain meme clips/images (source list needed: previous sources were not in inventory receipts; Git-FED to confirm download sources or upload his copies).
- [ ] BUILD: convert to playable full-screen format, silent versions, image set; store in the ONE repo automatically; index list (name, trigger word/context, file).

## 4. Sounds / SFX
Deleted: sfx-his-only 24 mp3/1,240,900 B; locked sounds 19/2,657,134 B (bruh, duck-quack, gotcha, drum-roll, crowd-gasp, confirm-select, end-stinger + presets); sound-hunt 14 webm/60,776,227 B; sfx-test renders.
- [ ] DECIDE/UPLOAD: his-only sounds list — which sounds, exact source for each (his upload vs download).
- [ ] DOWNLOAD/BUILD: re-obtain each sound, make low-volume versions + preset doc per sound (when/where used, volume).
- [ ] BUILD: sounds index in repo; no sound used that is not in the index.

## 5. Avatar
Deleted: avatar loop mov 7,403,450 B + cutout PNG, avatar-pops set, Drive avatar PNG 2,534,033 B, avatar test mp4s.
- [ ] UPLOAD/DECIDE: mascot/avatar source image (exact file Git-FED wants; do not regenerate a substitute).
- [ ] BUILD: avatar loop animation, cutout, pop variants + spec, subscribe gif if wanted.

## 6. Lights / snow / holiday
Deleted: lights loop mov 24,929,478 B, holiday folder 8 files/158,834,424 B, Drive lights-carousel-slow.mov 101,623,689 B + make_carousel.py.
- [ ] DECIDE: is holiday lights/snow wanted in the new flow at all, and which season/theme.
- [ ] BUILD/DOWNLOAD: lights loop/carousel render + snow overlay if approved.

## 7. Commercials
Deleted: local commercials 7/27,774,701 B, cache-everything commercial 3/9,324,882 B, Drive 2 mp4/6,330,833 B, GitLab commercials 4/22,683,961 B.
- [ ] DECIDE: commercial content (what is being sold, odd/even episode versions, length, voice/text).
- [ ] BUILD: commercial renders + preset doc.

## 8. End card
Deleted: end-cards 6/14,961,611 B, cache-everything endcard 2/2,395,881 B.
- [ ] DECIDE: end card design/text/length, subscribe element.
- [ ] BUILD: end card render + preset.

## 9. Live chat
Deleted: gen_chat scripts, LOCKED-CHAT-CARD-PRESET, chat-messages-ep01..ep10.json, chat renders ep02.
- [ ] BUILD: chat generator script (transparent live chat), preset doc (font, size, speed, position).
- [ ] BUILD per episode: chat messages json generated from transcript.
- [ ] DECIDE: chat style spec if different from before.

## 10. Pop cards
Deleted: cards 6/46,638 B + summary cards, card screenshots.
- [ ] BUILD: pop card templates (title/summary/topic cards), preset (timing, size, position, max per minute).
- [ ] DECIDE: card design/text rules.

## 11. Hook zoom
Deleted with flow/cache (face zoom was scrapped Dec 23; hook zoom is on this restart list per Git-FED order).
- [ ] DECIDE: hook zoom spec — first-seconds zoom, amount, duration, on what (face/screen). Confirm this is hook-only, not the scrapped face-zoom lane.
- [ ] BUILD: hook zoom step in flow + test render proof.

## 12. Subtitles
Deleted: subtitle templates, 116 .ass in dump zip, ep01-subs.ass, sfx-test .ass files.
- [ ] BUILD: subtitle style template (font, size, position, pop style), generation from transcript, burn-in step.
- [ ] DECIDE: subtitle style if changing.

## 13. Intro
Deleted: intro 2/8,529,183 B, intro-late-night pair, fast-whoosh-intro.mp3.
- [ ] DECIDE: intro content/length/music.
- [ ] BUILD: intro render + whoosh sound.

## 14. Summary
Deleted: summary cards 7/46,506 B.
- [ ] BUILD: summary segment template (end-of-episode recap cards/text), preset.

## 15. Music
Deleted: Pokemon bed mp3 301,578,448 B (local + Drive), cache-everything music 2/5,760,553 B, music scripts.
- [ ] DECIDE/UPLOAD/DOWNLOAD: background music bed — same Pokemon lofi or new; rights/DMCA source confirmed by Git-FED. 301 MB file also hits the repo size decision in section 1.
- [ ] BUILD: bed mixing step (volume under voice), make_bed script if needed.

## 16. Flow / workflow doc
Deleted: local workflow/ + combined-workflow/ + repo-update templates + adobe-backup, repo workflow/ docs, WORKFLOW-v2.4..v4.7 in dump.
- [ ] DECIDE: Git-FED dictates/approves the new flow, step by step, before any build. One flow doc, dated changes, version bumped.
- [ ] BUILD: flow doc written first, stored in the ONE repo; every build follows it; sound-check gate (whole-file silence scan, levels at hook/intro/main/middle/end/summary/ad/end card, silence over 2s = fail), meme rules, Draft-only titling, one podcast/episode at a time.
- [ ] BUILD: cache-everything replacement = the ONE repo only. No local/Drive/GitLab duplicate caches. Automatic store rule: every download/cache/action goes to GitHub one place, same run, with receipt.

## 17. Tools / scripts (deleted with repos/cache)
- [ ] BUILD: video editor skill/scripts, chat generator, subtitle generator, meme inserter, sound inserter, render pipeline, sound-check scanner. All stored in the ONE repo.
- [ ] DECIDE: Adobe lane stays scrapped unless Git-FED re-orders it.

## Order of restart (proposed, Git-FED approves)
1. Git-FED approves this list + exact ONE GitHub place (+ video-size decision).
2. Create repo + flow doc skeleton. Nothing downloaded before step 1.
3. Git-FED uploads raw podcasts + avatar source + any his-only sounds/music.
4. Re-obtain memes/sounds/music; build avatar/lights/commercials/endcard/intro/cards/chat/subtitle templates; store each in repo as it lands.
5. Test build one episode, proof shown, then go.

## Blockers only Git-FED can clear
- Exact ONE place (account + repo name) and large-video storage decision.
- Raw podcast re-upload (nothing can restart episodes without it).
- Avatar source image, his-only sound sources, music choice/rights.
- Flow dictation/approval, hook zoom spec, commercial/endcard/intro content.

## Update Dec 24 23:58 EST
- Git-FED deleted Drive YouTube related himself.
- Delete GitHub side all YouTube related.
- Restart assets must include motion graphics workflow.
- Tomorrow test all day.
- No downloads until list shown Git-FED.
