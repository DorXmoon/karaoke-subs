# karaoke-subs

Turn **word-level transcripts into styled karaoke subtitles** (`.ass` / `.srt`).

Feed it word timestamps from any Whisper engine and get back ready-to-burn
karaoke captions — the per-word highlight style used all over TikTok / Reels /
Shorts. The core has **no heavy dependencies**: no torch, no whisper required.

[![CI](https://github.com/DorXmoon/karaoke-subs/actions/workflows/ci.yml/badge.svg)](https://github.com/DorXmoon/karaoke-subs/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/karaoke-subs.svg)](https://pypi.org/project/karaoke-subs/)
[![Python](https://img.shields.io/pypi/pyversions/karaoke-subs.svg)](https://pypi.org/project/karaoke-subs/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## Requirements

- **Python 3.9+** (the core has no other required dependencies).
- *(optional)* **faster-whisper** — only if you use the built-in `transcribe()`
  helper; installed via the `[whisper]` extra below.
- *(optional)* **ffmpeg** — only to burn the subtitles onto a video. Download it
  from [ffmpeg.org/download.html](https://ffmpeg.org/download.html).

Check your Python with `python --version`. No Python yet? Get it from
[python.org/downloads](https://www.python.org/downloads/).

## Install

```bash
pip install karaoke-subs
# with the optional one-call Whisper helper:
pip install "karaoke-subs[whisper]"
```

To install from source instead:

```bash
git clone https://github.com/DorXmoon/karaoke-subs.git
cd karaoke-subs
pip install -e .
```

## Quick start

You already have word timestamps (from faster-whisper, openai-whisper or
whisperx)? Convert them:

```python
from karaoke_subs import from_faster_whisper, to_ass

# segments from faster-whisper, transcribed with word_timestamps=True
words = from_faster_whisper(segments)

ass = to_ass(words, style="tiktok", play_res=(1080, 1920))
open("captions.ass", "w", encoding="utf-8").write(ass)
```

Burn it onto a video with ffmpeg:

```bash
ffmpeg -i in.mp4 -vf "ass=captions.ass" -c:a copy out.mp4
```

### From raw audio in one call (optional extra)

```python
from karaoke_subs import transcribe, to_ass

words = transcribe("audio.mp3", model="small")   # needs [whisper] extra
open("out.ass", "w", encoding="utf-8").write(to_ass(words, style="tiktok"))
```

### Plain SRT

```python
from karaoke_subs import to_srt

open("subs.srt", "w", encoding="utf-8").write(to_srt(words, mode="line"))
# mode="word" -> one cue per word (pop-on karaoke look)
```

## Styling

Use a preset (`default`, `tiktok`, `minimal`) or a full `Style`:

```python
from karaoke_subs import Style, to_ass

style = Style(
    font="Montserrat",
    size=72,
    base="#FFFFFF",        # colour before a word is sung
    highlight="#33FF66",   # colour it turns as it is spoken
    outline_color="#000000",
    outline=3,
    bold=True,
    alignment=5,           # ASS numpad: 5 = dead center
)
to_ass(words, style=style)
```

The karaoke fill is done with native ASS `{\k}` tags, so it animates in any
player that supports ASS (VLC, mpv, ffmpeg/libass).

## Line grouping

Both `to_ass` and `to_srt` group words into readable lines; tune it inline:

```python
to_ass(
    words,
    max_words=4,       # words per line
    max_chars=30,      # characters per line
    max_gap=0.6,       # start a new line after a 0.6s+ pause
    max_duration=5.0,  # never let a line run longer than 5s
)
```

Or group once and reuse:

```python
from karaoke_subs import group_words
lines = group_words(words, max_words=3)
to_ass(words, lines=lines)
```

## Input adapters

| Engine                         | Adapter                          |
|--------------------------------|----------------------------------|
| faster-whisper                 | `from_faster_whisper(segments)`  |
| openai-whisper / whisperx      | `from_whisper(result_dict)`      |
| anything (list of dicts)       | `words_from_dicts(items)`        |

All expect word timestamps to be enabled in the engine.

## Development

```bash
pip install -e ".[dev]"
pytest
```

## License

MIT © DorXmoon
