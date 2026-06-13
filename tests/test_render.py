from karaoke_subs import Style, Word, to_ass, to_srt
from karaoke_subs.ass import _ass_color, _ass_time
from karaoke_subs.srt import _srt_time


def sample():
    return [
        Word("Hello", 0.0, 0.5),
        Word("brave", 0.5, 0.9),
        Word("world", 1.0, 1.6),
    ]


# --- time / colour helpers -------------------------------------------------

def test_ass_time_format():
    assert _ass_time(0) == "0:00:00.00"
    assert _ass_time(3661.5) == "1:01:01.50"


def test_srt_time_format():
    assert _srt_time(0) == "00:00:00,000"
    assert _srt_time(3661.5) == "01:01:01,500"


def test_ass_color_is_bgr_with_alpha():
    assert _ass_color("#FF0000") == "&H000000FF"  # red -> BBGGRR
    assert _ass_color("#00FF00") == "&H0000FF00"
    assert _ass_color("#112233") == "&H00332211"


# --- ASS -------------------------------------------------------------------

def test_ass_has_sections_and_events():
    out = to_ass(sample(), style="tiktok", play_res=(1080, 1920))
    assert "[Script Info]" in out
    assert "[V4+ Styles]" in out
    assert "[Events]" in out
    assert "PlayResX: 1080" in out
    assert "PlayResY: 1920" in out
    assert out.count("Dialogue:") == 1  # one grouped line


def test_ass_karaoke_tags_present_per_word():
    out = to_ass(sample(), max_gap=99)
    dialogue = [ln for ln in out.splitlines() if ln.startswith("Dialogue:")][0]
    assert dialogue.count("\\k") == 3
    assert "Hello" in dialogue and "world" in dialogue


def test_ass_accepts_style_object():
    out = to_ass(sample(), style=Style(size=80, bold=False))
    assert ",80," in out


# --- SRT -------------------------------------------------------------------

def test_srt_line_mode():
    out = to_srt(sample(), mode="line", max_gap=99)
    assert "1\n00:00:00,000 --> 00:00:01,600\nHello brave world" in out


def test_srt_word_mode_one_cue_per_word():
    out = to_srt(sample(), mode="word")
    blocks = [b for b in out.strip().split("\n\n")]
    assert len(blocks) == 3
    assert blocks[0].endswith("Hello")
