"""Visual styles for ASS karaoke output."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

__all__ = ["Style", "PRESETS", "resolve_style"]


@dataclass
class Style:
    """Appearance of the subtitles.

    Colours are ``#RRGGBB`` strings. ``base`` is the colour of words not yet
    sung; ``highlight`` is the colour a word turns as it is spoken (the karaoke
    fill). ``alignment`` uses the ASS numpad convention (1=bottom-left,
    2=bottom-center, 5=middle-center, 8=top-center, ...).
    """

    font: str = "Arial"
    size: int = 48
    base: str = "#FFFFFF"
    highlight: str = "#FFE000"
    outline_color: str = "#000000"
    outline: float = 2.0
    shadow: float = 0.5
    bold: bool = True
    alignment: int = 2
    margin_l: int = 40
    margin_r: int = 40
    margin_v: int = 70


PRESETS: Dict[str, Style] = {
    "default": Style(),
    "tiktok": Style(
        font="Arial",
        size=64,
        base="#FFFFFF",
        highlight="#33FF66",
        outline_color="#000000",
        outline=3.0,
        shadow=0.0,
        bold=True,
        alignment=5,  # dead center, the classic short-form placement
    ),
    "minimal": Style(
        size=40,
        base="#CFCFCF",
        highlight="#FFFFFF",
        outline=1.5,
        shadow=0.0,
        bold=False,
    ),
}


def resolve_style(style) -> Style:
    """Accept a :class:`Style`, a preset name, or ``None`` (-> default)."""
    if style is None:
        return PRESETS["default"]
    if isinstance(style, Style):
        return style
    if isinstance(style, str):
        try:
            return PRESETS[style]
        except KeyError:
            raise ValueError(
                f"unknown style preset {style!r}; "
                f"available: {', '.join(sorted(PRESETS))}"
            )
    raise TypeError("style must be a Style, a preset name, or None")
