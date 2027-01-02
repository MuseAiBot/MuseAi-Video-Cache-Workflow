# Build Readiness

Cache first. A build is ready only when the cache it reuses is indexed, the piece is proven, and nothing needed was deleted to get there.

Repository: https://github.com/MuseAiBot/MuseAi-Video-Cache-Workflow

## Before building
- Read [FLOW.md](FLOW.md) and [NOTES.md](NOTES.md) before acting. Read the current repository head first.
- Check [cache/INDEX.md](cache/INDEX.md) for a normalized segment before rendering a new one. Reuse cache; never remove it.
- Confirm every reused piece is indexed with path, bytes, and hash where available.
- Assets are added, never changed or overlapped: intro, commercials, end card, avatar, lights, memes, sounds, music, cards, subtitles, summary, motion graphics.
- Hook: black-and-white zoom, no subtitles on the hook.
- No live chat information in this repository. Never publish videos. Draft only.

## Piece gate
- One piece at a time: build one piece, show proof, wait for Git-FED's verdict, then the next piece.
- Ready is not permission to begin the next piece.
- Save to GitHub before and after every action, and report the updated repository link.

## Sound proof
- Whole-file silence scan before calling any video good. Silence over 2 seconds is a fail.
- Report levels with numbers at hook, intro, main, middle, end, summary, commercial, and end card.
- No upload until the sound check passes. A watched frame is not sound proof.

## Cache indexing after a build
- Index every new normalized segment in [cache/INDEX.md](cache/INDEX.md) so the next build reuses it instead of rendering again.
- Log the build in [CACHE-REUSE-LOG.md](CACHE-REUSE-LOG.md): cache reused, cache missed and why, new cache saved. A miss adds cache, it never removes cache.
- Name any unneeded non-cache on [REMOVE-LIST.md](REMOVE-LIST.md). Held means not deleted; delete only with Git-FED approval by name.
- Add and edit more than delete, every daily update. Cache never removed.
- No dates at the top of files or lists.

## Start here
- [Cache heart](CACHE-HEART.md)
- [Piece proof record](PIECE-PROOF.md)
- [Cache reuse log](CACHE-REUSE-LOG.md)
- [Lane proof](LANE-PROOF.md)
- [Draft checklist](DRAFT-CHECKLIST.md)
- [Flow](FLOW.md)
- [Normalized segment cache](cache/INDEX.md)
- [Remove list, held](REMOVE-LIST.md)

