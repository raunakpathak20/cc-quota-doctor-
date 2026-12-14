# Contributing

Thanks for helping! This is a small, dependency-free Python tool, so contributions are easy to review.

## Good first contributions
- **A new check.** Each check in `fixes()` in `cc_quota_doctor/core.py` is a few lines: it detects one pattern that wastes quota and suggests one fix. Add a test for it.
- **Numbers look off?** Open an issue with a redacted report (`cc-quota-doctor --share --out share.json`). Never paste raw transcripts.
- **Transcript format changes.** Claude Code's transcript format is undocumented. If a new version breaks parsing, a fix plus a synthetic sample in `tests/make_sample.py` is very welcome.
- Docs, typos, Windows/macOS fixes.

## Rules
1. **No network calls and no runtime dependencies.** Standard library only. This is a privacy promise in the README.
2. **No real data in tests.** Tests use synthetic transcripts from `tests/make_sample.py`.
3. **Be honest about uncertainty.** Anthropic doesn't publish how token types count against plan limits. Don't word output as if it does.
4. Keep it working on Python 3.9+ and on Windows.

## Dev setup
```bash
git clone https://github.com/raunakpathak20/cc-quota-doctor-.git
cd cc-quota-doctor-
python -m unittest discover -s tests
python tests/make_sample.py sample          # synthetic transcripts, no real data
python -m cc_quota_doctor --projects-dir sample/home/.claude/projects --home sample/home
```

## Releasing (maintainers)
1. Bump `__version__` in `cc_quota_doctor/__init__.py` and add a `CHANGELOG.md` entry.
2. Merge to `main`, then create a GitHub Release with tag `vX.Y.Z`.
3. The `Publish to PyPI` workflow builds, tests and uploads it.
