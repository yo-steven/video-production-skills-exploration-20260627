# video-production-skills-exploration-20260627

This repo is a learning experiment by Steven Li based on [Pluviobyte/video-production-skills](https://github.com/Pluviobyte/video-production-skills).

It is not affiliated with the original project. It records one day's experiment with the codebase.

## What's different from upstream

- Added empty `__init__.py` to `black-white-text-opener/scripts/` and `reference-video-replica-qc/scripts/` so tests can import modules as packages.
- Wrote `test_create_opener_plan.py` covering `text_units`, `build_typing_events`, and preset validation (12 test cases).
- Wrote `test_compare_videos.py` covering `sha256`, `ffprobe`, `videos_cmp`, `metric`, `write_report` using mock (10 test cases).
- Wrote `test_extract_halfsec_frames.py` covering `duration`, `safe_time`, `make_contact_sheet` using mock (5 test cases).
- Added `.github/workflows/test.yml` to run tests on push/PR to `main`. Total added: 6 files, roughly 270 lines of code and YAML.

## Status

This repo is not maintained. Issues filed here will not be addressed. If you want the maintained version of the project, use [the upstream repo](https://github.com/Pluviobyte/video-production-skills).

If something here is useful, port it upstream yourself or open an issue on the upstream repo with a link to this work.

The original project workflow files are stored in `UPSTREAM_WORKFLOWS_DISABLED/` for reference. They are not active in this snapshot.

## License

No upstream license file was detected.

## Upstream attribution

Original project: Pluviobyte/video-production-skills
Upstream commit at fork time: a3f743ef4274b84a057513430f8fea4c424f0147
