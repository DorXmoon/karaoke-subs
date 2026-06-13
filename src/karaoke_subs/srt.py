"""Render lines to SubRip (.srt)."""

from __future__ import annotations

from typing import Iterable, Optional

from .grouping import group_words
from .models import Line, Word

__all__ = ["to_srt"]


def _srt_time(t: float) -> str:
    """Seconds -> ``HH:MM:SS,mmm``."""
    if t < 0:
        t = 0.0
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def to_srt(
    words: Iterable[Word],
    mode: str = "line",
    lines: Optional[Iterable[Line]] = None,
    **group_kwargs,
) -> str:
    """Render ``words`` to a ``.srt`` document string.

    :param mode: ``"line"`` groups words into readable lines; ``"word"`` emits
        one cue per word (the "pop-on" / TikTok karaoke look).
    :param lines: pre-grouped lines (overrides ``mode``/grouping).
    """
    if lines is None:
        if mode == "word":
            lines = [Line([w]) for w in words]
        elif mode == "line":
            lines = group_words(words, **group_kwargs)
        else:
            raise ValueError("mode must be 'line' or 'word'")

    blocks = []
    for i, line in enumerate(lines, start=1):
        blocks.append(
            "{n}\n{start} --> {end}\n{text}".format(
                n=i,
                start=_srt_time(line.start),
                end=_srt_time(line.end),
                text=line.text,
            )
        )
    return "\n\n".join(blocks) + "\n"
