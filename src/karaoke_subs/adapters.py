"""Convert transcription output from common engines into :class:`Word` lists.

These accept the per-word structures produced by openai-whisper, faster-whisper
and whisperx (all expose ``word``/``text`` + ``start`` + ``end`` once word
timestamps are enabled).
"""

from __future__ import annotations

from typing import Any, Iterable, List

from .models import Word

__all__ = ["from_whisper", "from_faster_whisper", "words_from_dicts"]


def _text_of(obj: Any) -> str:
    for attr in ("word", "text"):
        val = getattr(obj, attr, None)
        if val is not None:
            return val
    raise TypeError(f"cannot find word text on {obj!r}")


def from_whisper(result: dict) -> List[Word]:
    """openai-whisper / whisperx result dict (``transcribe(..., word_timestamps=True)``)."""
    words: List[Word] = []
    for segment in result.get("segments", []):
        for w in segment.get("words", []):
            text = w.get("word", w.get("text", ""))
            if text.strip():
                words.append(Word(text, w["start"], w["end"]))
    return words


def from_faster_whisper(segments: Iterable[Any]) -> List[Word]:
    """faster-whisper ``segments`` iterable (``transcribe(..., word_timestamps=True)``)."""
    words: List[Word] = []
    for segment in segments:
        for w in getattr(segment, "words", None) or []:
            text = _text_of(w)
            if text.strip():
                words.append(Word(text, w.start, w.end))
    return words


def words_from_dicts(items: Iterable[dict]) -> List[Word]:
    """Flat list of ``{"text"/"word", "start", "end"}`` dicts."""
    words: List[Word] = []
    for it in items:
        text = it.get("word", it.get("text", ""))
        if text.strip():
            words.append(Word(text, it["start"], it["end"]))
    return words
