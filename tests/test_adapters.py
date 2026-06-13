from types import SimpleNamespace

from karaoke_subs import from_faster_whisper, from_whisper, words_from_dicts


def test_from_whisper_dict():
    result = {
        "segments": [
            {"words": [
                {"word": "Hello", "start": 0.0, "end": 0.4},
                {"word": " ", "start": 0.4, "end": 0.4},  # blank dropped
                {"word": "world", "start": 0.5, "end": 1.0},
            ]},
        ]
    }
    words = from_whisper(result)
    assert [x.text for x in words] == ["Hello", "world"]
    assert words[0].start == 0.0 and words[1].end == 1.0


def test_from_faster_whisper_objects():
    seg = SimpleNamespace(words=[
        SimpleNamespace(word="Hi", start=0.0, end=0.3),
        SimpleNamespace(word="there", start=0.4, end=0.9),
    ])
    words = from_faster_whisper([seg])
    assert [x.text for x in words] == ["Hi", "there"]


def test_faster_whisper_handles_missing_words():
    seg = SimpleNamespace(words=None)
    assert from_faster_whisper([seg]) == []


def test_words_from_dicts():
    items = [
        {"text": "a", "start": 0, "end": 1},
        {"text": "", "start": 1, "end": 1},
        {"word": "b", "start": 1, "end": 2},
    ]
    words = words_from_dicts(items)
    assert [x.text for x in words] == ["a", "b"]
