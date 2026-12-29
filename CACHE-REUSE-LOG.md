# Cache Reuse Log

Cache is the heart and body of this repository. This log proves the cache is working: every build records what it reused, what it had to rebuild, and what new cache it saved for next time.
Cache never removed. A cache miss is never a reason to delete cache; it is a reason to add and index more cache.

Repository: https://github.com/MuseAiBot/MuseAi-Video-Cache-Workflow

## How to use this log
- Before building a piece, check [cache/INDEX.md](cache/INDEX.md) and this log for a proven segment first. Reuse beats rendering again.
- After building a piece, add one entry below: cache reused, cache missed and rebuilt, new cache saved and indexed.
- A segment reused with no change is proven cache. Name it proven so the next build trusts it without re-checking.
- A miss must name the reason: not indexed yet, wrong format, wrong length, or never built. Every miss ends with new cache indexed, or a named reason it cannot be cached.
- Assets are added only, never changed or overlapped. Reuse never edits the cached piece.
- Fill the piece proof in [PIECE-PROOF.md](PIECE-PROOF.md) with the same reuse entry. This log is the running record; the proof is the per-piece record.
- Unneeded non-cache goes on [REMOVE-LIST.md](REMOVE-LIST.md), held until Git-FED approves it by name. Add and edit more than delete.
- No dates at the top of files or lists. Never publish videos. Draft only.

## Entry template
- Episode and piece:
- Cache reused, path, bytes, hash, proven or first reuse:
- Cache missed and rebuilt, and why:
- New cache saved and indexed in cache/INDEX.md, path, bytes, hash, or none and why:
- Render time saved by reuse, or unknown:

## Log
- No build entries yet. The first entry is added with the next piece build, naming the normalized intro, commercial, and end segments it reuses from cache/INDEX.md.

## Proven cache
- Nothing marked proven yet. A segment earns proven after one full reuse with no change and a passing sound check in PIECE-PROOF.md.
