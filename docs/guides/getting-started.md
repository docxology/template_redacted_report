# Getting started — template_redacted_report

Python >= 3.14 and uv. Full repository tests depend on the pinned docxology/template SDK wheel and are normally run from the template monorepo (`scripts/pipeline/stage_01_test.py --project templates/template_redacted_report --project-only`); the standalone standard tests in `tests/test_repository_standard.py` need only pytest and pyyaml.

## Repository layout

- `docs/` — documentation, guides, manuscript, API notes, release notes
- `tests/` — test suite
- `.github/workflows/` — continuous integration
- stack manifest: `pyproject.toml`

## First checks

```bash
python -m pytest tests/ -q
python scripts/check_versioning.py --root .
python scripts/render_manuscript.py --root . --validate-only
```

See [../verification.md](../verification.md) for what each command proves and
[../repository-standard.md](../repository-standard.md) for the standard.
