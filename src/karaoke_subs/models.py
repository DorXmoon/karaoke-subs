"""Core data types: timed words and the lines they group into."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List

__all__ = ["Word", "Line"]


@dataclass
class Word:
    """A single spoken word with its time span (seconds)."""

    text: str
    start: float
    end: float

    def __post_init__(self) -> None:
        self.text = self.text.strip()
        self.start = float(self.start)
        self.end = float(self.end)
        if self.end < self.start:
            raise ValueError(
                f"word {self.text!r} ends ({self.end}) before it "
                f"starts ({self.start})"
            )

    @property
    def duration(self) -> float:
        return self.end - self.start


@dataclass
class Line:
    """A group of consecutive words shown on screen together."""

    words: List[Word]

    def __post_init__(self) -> None:
        if not self.words:
            raise ValueError("a Line needs at least one word")

    @property
    def start(self) -> float:
        return self.words[0].start

    @property
    def end(self) -> float:
        return self.words[-1].end

    @property
    def text(self) -> str:
        return " ".join(w.text for w in self.words)
