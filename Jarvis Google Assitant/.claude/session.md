# Session notes

## Done
- Repo restructured into src/jarvis (speech, commands, config, auth, gui, main).
- Reports in docs/, old scripts in archive/ (credentials scrubbed, no .whl files).
- README, CHANGELOG, requirements.txt, .gitignore, .env.example added.
- Secrets moved to env vars / .env. Smoke-tested with stubbed audio libs.

## Left to do
- Nothing committed yet.
- Rotate the old Gmail password (still in git history).
- Test on a real mic: `cd src && python -m jarvis` and `--gui`.
- Optional: add real tests, scrub history (git filter-repo).

## Decisions
- Kept archive/ but removed the zip (it is in git history).
