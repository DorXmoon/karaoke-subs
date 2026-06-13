"""Group a flat stream of words into readable subtitle lines."""

from __future__ import annotations

from typing import Iterable, List

from .models import Line, Word

__all__ = ["group_words"]


def group_words(
    words: Iterable[Word],
    max_words: int = 5,
    max_chars: int = 42,
    max_gap: float = 0.8,
    max_duration: float = 7.0,
) -> List[Line]:
    """Split ``words`` into lines.

    A new line is started whenever adding the next word would break any of the
    limits: word count, character count, the silent gap since the previous word
    (``max_gap``), or the total line duration (``max_duration``). A single word
    that already exceeds a limit still gets its own line rather than being
    dropped.

    :param words: iterable of :class:`~karaoke_subs.models.Word`.
    :param max_words: max words per line.
    :param max_chars: max characters per line (including the joining spaces).
    :param max_gap: start a new line if the pause before a word exceeds this.
    :param max_duration: max wall-clock length of a line, in seconds.
    """
    if max_words < 1:
        raise ValueError("max_words must be >= 1")

    lines: List[Line] = []
    current: List[Word] = []

    for word in words:
        if current:
            prospective_chars = (
                sum(len(w.text) for w in current)
                + len(current)  # spaces between words + new word
                + len(word.text)
            )
            gap = word.start - current[-1].end
            too_long = (word.end - current[0].start) > max_duration
            if (
                len(current) >= max_words
                or prospective_chars > max_chars
                or gap > max_gap
                or too_long
            ):
                lines.append(Line(current))
                current = []
        current.append(word)

    if current:
        lines.append(Line(current))
    return lines
