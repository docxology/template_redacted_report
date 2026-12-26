# Testing — template_redacted_report

## Main test command

```bash
python -m pytest tests/ -q
```

`python -m pytest tests/ -q` runs the repository suite when the template SDK wheel (`TEMPLATE_SDK_WHEEL`) and dependencies are installed as in README. CI runs `tests/test_repository_standard.py` plus versioning, manuscript validation, and API-doc freshness; full template-monorepo tests remain the release gate.

## Additional repository gates

```bash
python scripts/build_api_docs.py --check
```

```bash
python scripts/check_versioning.py --root .
```


## Repository-standard test

`tests/test_repository_standard.py` reads real tracked files and verifies the
required standard surfaces, manuscript section contract (no unresolved
placeholders), version consistency across manifests/citation/changelog, and
README/CI/docs presence. Run it with:

```bash
python -m pytest --noconftest tests/test_repository_standard.py -q
```

CI in `.github/workflows/` invokes this test in a `compliance` job alongside
version, manuscript, and API-doc checks.
