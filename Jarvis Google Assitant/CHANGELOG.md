# Changelog

## [Unreleased]

### Changed
- Reorganised the repo into a `src/jarvis` package. The voice-only and GUI versions now share one set of commands.
- Reports moved to `docs/`.
- Run with `python -m jarvis` or `python -m jarvis --gui`.
- Program paths no longer contain a user name. They use `%LOCALAPPDATA%`.
- Search phrases are URL-encoded.
- Wikipedia errors are spoken, not a crash.

### Added
- README, `requirements.txt`, `.gitignore` and `.env.example`.
- Settings through environment variables or a `.env` file.
- "open word" (the old "open world" still works).

### Removed
- Email address, email password and access password from the source code. Set them in `.env`.
- The old zip. Its scripts are in `archive/`, without credentials and without the PyAudio `.whl` files.
