# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/) and the project adheres to
[Semantic Versioning](https://semver.org/).

## [0.1.0] - 2026-06-13

### Added
- Word/Line data model and `group_words` line-grouping (limits on word count,
  characters, silence gap and duration).
- `to_ass` — karaoke `.ass` with per-word `\k` highlight timing, configurable
  `Style` and `tiktok`/`minimal`/`default` presets, custom `play_res`.
- `to_srt` — `line` (grouped) and `word` (pop-on) modes.
- Engine adapters: `from_whisper` (openai-whisper/whisperx), `from_faster_whisper`,
  `words_from_dicts`.
- Optional `transcribe()` helper (extra `whisper` -> faster-whisper), loaded
  lazily so the core stays dependency-free.
- Test suite + CI across Python 3.9–3.13.
