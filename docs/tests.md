# Native verification

Tests cover release-audit behavior, redaction edge cases, residual-risk detection, source-safe ledgers, hash manifests, reviewer gates, typed fixture loading, canonical two-run JSON equality, real CLI execution, malformed/missing input failures, and checks that an invented canary and fixture segment text are absent from the two generated JSON outputs.

From the repository root, prepare the [matching SDK and development environment](../README.md#standalone-project-commands)
and run the coverage gate. The configured pytest defaults include strict
marker checking. This command runs without a marker-selection expression.

```bash
.venv/bin/python -I -m pytest tests/ --cov=src --cov-fail-under=90
```

The manuscript binding tests check the [results](manuscript/02_results.md)
against a fresh canonical audit and verify both figure references against the
registry and disk. They compare the regenerated audit and ledger schema
identifiers to the artifact writer's declared constants. They also confirm
that `analysis.scripts` in [the manuscript config](manuscript/config.yaml)
names `01_generate_release_artifacts.py` and `02_build_figures.py` in order
and that both entry points exist.

The native tests and the proof PDF byline lookup resolve the tracked manuscript
from the repository layout: the standalone export uses `docs/manuscript/`, and
the monorepo uses `manuscript/`. The byline test compares the generated PDF
with the author declared in that project's configuration.

## Archived test summary

The [retained test summary](https://github.com/docxology/template_redacted_report/blob/aa81819ff14afb587358627aaabb3dccef59df35/output/reports/test_results.json)
matches the report committed in the
[August 2026 Template history](https://github.com/docxology/template/commit/3b0a297b15de29c8038059c63df35a9762f28749).
Its counts and coverage describe that stored result. The report has no test
command, environment, or source revision for the original run. Use the native
gate above to verify the checkout you are reviewing.
