# Changelog

## Unreleased
- Packaging for PyPI: `pip install cc-quota-doctor`, `pipx run cc-quota-doctor`, `uvx cc-quota-doctor`.
- CI on Linux, macOS and Windows (Python 3.9 and 3.13); release workflow with PyPI Trusted Publishing.
- CONTRIBUTING guide and issue templates.

## 0.3.0 (2026-10-19)
- `--share`: redacted, numbers-only report with a self-check that refuses to write if a path, folder name or session id would leak.
- `--out`: write the report as UTF-8 (safe on Windows PowerShell).

## 0.2.0 (2026-10-18)
- TTL-aware idle detection: reports cache rebuilds after > 60 min and > 5 min gaps; `--idle-minutes`.
- Detects mid-session model switches.
- Clearer wording: cache reads are a share of raw tokens, not of quota.

## 0.1.0 (2026-10-18)
- First release: per-project and per-session token breakdown, subagent share, startup context, CLAUDE.md sizes, largest tool outputs, top 3 fixes.
