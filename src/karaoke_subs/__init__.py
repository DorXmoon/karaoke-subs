"""karaoke-subs: word-level transcripts -> styled karaoke ASS/SRT subtitles.

The core has no heavy dependencies: feed it word timestamps (from any Whisper
engine) and it renders subtitles. Running Whisper itself is an optional extra
(:func:`transcribe`, needs ``pip install karaoke-subs[whisper]``).
"""

from __future__ import annotations

from typing import Any

from .adapters import from_faster_whisper, from_whisper, words_from_dicts
from .ass import to_ass
from .grouping import group_words
from .models import Line, Word
from .srt import to_srt
from .styles import PRESETS, Style

__all__ = [
    "Word",
    "Line",
    "Style",
    "PRESETS",
    "group_words",
    "to_ass",
    "to_srt",
    "from_whisper",
    "from_faster_whisper",
    "words_from_dicts",
    "transcribe",
]

__version__ = "0.1.0"

# Optional helper that actually runs Whisper; loaded lazily so importing the
# package never pulls faster-whisper/torch.
_LAZY = {"transcribe"}


def __getattr__(name: str) -> Any:
    if name in _LAZY:
        from . import transcribe as _mod

        return getattr(_mod, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
