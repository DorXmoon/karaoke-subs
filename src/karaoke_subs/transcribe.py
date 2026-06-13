"""Optional convenience wrapper that runs faster-whisper for you.

Requires the ``whisper`` extra: ``pip install karaoke-subs[whisper]``.
"""

from __future__ import annotations

from typing import List

from .adapters import from_faster_whisper
from .models import Word

__all__ = ["transcribe"]


def transcribe(
    audio: str,
    model: str = "base",
    language: str = None,
    device: str = "auto",
    compute_type: str = "default",
    **kwargs,
) -> List[Word]:
    """Transcribe ``audio`` and return word-level :class:`Word` objects.

    Thin wrapper over ``faster_whisper.WhisperModel`` with word timestamps
    enabled. Extra ``kwargs`` are forwarded to ``model.transcribe``.
    """
    try:
        from faster_whisper import WhisperModel
    except ImportError as exc:  # pragma: no cover - depends on optional extra
        raise ImportError(
            "transcribe() needs faster-whisper; "
            "install it with: pip install karaoke-subs[whisper]"
        ) from exc

    wm = WhisperModel(model, device=device, compute_type=compute_type)
    segments, _info = wm.transcribe(
        audio, language=language, word_timestamps=True, **kwargs
    )
    return from_faster_whisper(segments)
