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

The native tests and the proof PDF byline lookup use the SDK to resolve the
tracked manuscript. The standalone export uses `docs/manuscript/`, and the
monorepo uses `manuscript/`. The byline test compares the generated PDF
with the author declared in that project's configuration.
