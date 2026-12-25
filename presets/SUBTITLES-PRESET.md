# Subtitles Preset

- First step. Adobe-style transparent subtitles, pop-up words.
- Main only, bottom, white words, current word yellow, last word yellow at line end, never clipped.
- Font Arial bold 54 at 1920x1080, black outline 4, margin bottom 70, 6 words per line.
- Builder: `tools/make_subtitles.py`, input word timestamps JSON, output ASS.
- Word timestamps from transcript. Names checked against audio before lock.
- No subtitles hook, intro, summary, commercial, end card unless ordered.
- Preview: `subtitles/subtitle-preview.jpg`
