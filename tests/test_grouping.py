import pytest

from karaoke_subs import Word, group_words


def w(text, start, end):
    return Word(text, start, end)


def test_splits_on_max_words():
    words = [w(str(i), i, i + 0.4) for i in range(7)]
    lines = group_words(words, max_words=3, max_gap=99, max_chars=999)
    assert [len(line.words) for line in lines] == [3, 3, 1]


def test_splits_on_silence_gap():
    words = [w("a", 0, 0.5), w("b", 0.6, 1.0), w("c", 3.0, 3.4)]
    lines = group_words(words, max_words=99, max_gap=0.8, max_chars=999)
    assert [line.text for line in lines] == ["a b", "c"]


def test_splits_on_char_limit():
    words = [w("hello", 0, 0.5), w("world", 0.6, 1.0), w("again", 1.1, 1.5)]
    lines = group_words(words, max_words=99, max_gap=99, max_chars=11)
    # "hello world" = 11 chars ok; adding " again" overflows
    assert [line.text for line in lines] == ["hello world", "again"]


def test_splits_on_duration():
    words = [w("a", 0, 0.5), w("b", 1, 1.5), w("c", 9, 9.5)]
    lines = group_words(words, max_words=99, max_gap=99, max_duration=5)
    assert [line.text for line in lines] == ["a b", "c"]


def test_oversized_single_word_gets_own_line():
    words = [w("x" * 100, 0, 1)]
    lines = group_words(words, max_chars=10)
    assert len(lines) == 1


def test_line_start_end_text():
    lines = group_words([w("a", 0.2, 0.5), w("b", 0.6, 1.2)], max_gap=99)
    line = lines[0]
    assert line.start == 0.2
    assert line.end == 1.2
    assert line.text == "a b"


def test_invalid_max_words():
    with pytest.raises(ValueError):
        group_words([], max_words=0)


def test_word_rejects_reversed_span():
    with pytest.raises(ValueError):
        Word("bad", 2.0, 1.0)
