# Lane Proof

Every editing lane proves it did its job with numbers and named cache pieces.
A lane name is not proof. A finished render is not proof by itself.

Repository: https://github.com/MuseAiBot/MuseAi-Video-Cache-Workflow

## Remove-silence lane
- Silence and dead air are actually removed, not only marked or lowered.
- Proof: whole-file silence scan after the cut. Silence over 2 seconds is a fail.
- Report the longest remaining silence and the levels at hook, intro, main, middle, end, summary, commercial, and end card.
- If silence remains on purpose, name the piece and the reason in the piece proof record. Unnamed silence is a gap.

## Sound-effects lane
- Effects come from the cache on file in this repository: `sounds/`, `music/`, and the indexed pieces they point to.
- Proof: name each effect used, its cache path, and where it lands in the piece.
- An effect with no cache path is a gap. Add the new effect to the cache and index it before the next build reuses it.
- Assets are added, never changed or overlapped.

## Intro and outro
- Intro and outro use the subscribe gif asset from the cache, added as-is, never edited or overlapped.
- Proof: name the asset path in the piece proof record and show it in the intro and outro frames.

## Lane verification
- Check every lane before calling a piece done: remove-silence, sound effects, subtitles, avatar, intro, commercials, summary, end card.
- Report gaps by lane name. A gap stays open until the proof above exists; it is never covered by saying the video looks good.
- Log cache reused, cache missed, and new cache saved in [CACHE-REUSE-LOG.md](CACHE-REUSE-LOG.md).
- Record the proof per piece in [PIECE-PROOF.md](PIECE-PROOF.md).

## Law
- Cache never removed. Add and edit more than delete, every daily update.
- Remove unneeded non-cache only. Deletions approved by Git-FED, or held on [REMOVE-LIST.md](REMOVE-LIST.md).
- No dates at the top of files or lists.
- No live chat information in this repository. Never publish videos. Draft only.

## Start here
- [Cache heart](CACHE-HEART.md)
- [Build readiness checklist](BUILD-READINESS.md)
- [Piece proof record](PIECE-PROOF.md)
- [Cache reuse log](CACHE-REUSE-LOG.md)
- [Normalized segment cache](cache/INDEX.md)
