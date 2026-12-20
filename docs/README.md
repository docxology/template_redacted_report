# docs - README.md

Design decisions and verification notes for the `template_redacted_report`
exemplar. The root contract is [`../AGENTS.md`](../AGENTS.md).

## Guides

- [Python and command interfaces](api/README.md)
- [Invented fixtures](fixtures.md) and [implementation](implementation.md)
- [Analysis and proof commands](commands.md) and [native verification](tests.md)
- [Manuscript source](manuscript/README.md) and [pinned render workflow](rendering.md)
- [Standalone fork and publishing metadata](standalone.md)

## Design decisions

### Text-free public projections

The audit writer in `src/redacted_report/artifacts.py` produces
`output/reports/redaction_audit.json` and `output/data/release_ledger.json`.
These projections carry sanitized metadata and digests. The comprehensive
packet stays in memory. The test suite verifies that a unique span from the
invented source is absent from both JSON outputs. The separate figure writer
produces `output/figures/figure_registry.json`.

### Volatile numbers are bound, not hand-maintained

`tests/test_manuscript_binding.py` regenerates the audit and checks the
measured results table against it. The same suite compares the regenerated
audit and ledger schema identifiers to the constants declared by the
artifact writer. Update the prose table from a fresh audit after changing
the fixture or the engine.

### Deterministic figures

`src/redacted_report/figures.py` renders the two declared figure types
(`domain_profile.yaml` `figure_types`) with matplotlib. Determinism requires:
fixed `svg.hashsalt`, no randomness, fixed canvas/palette, and stripping the
live `<dc:date>` SVG metadata line. `tests/test_figures.py` checks reproducible bytes between builds in one environment, plus
registry and geometry agreement against the tracked evidence.

### Organization-specific policies

`declared_release_policies()` exposes four invented adapters
(intelligence, law-enforcement, public-records, health-privacy) over the same
audit engine. The canonical pipeline stays on `intelligence_release_review`;
forks select their own policy for their own cleared fixtures.

## Verification workflow

The block below runs from the **monorepo root**. For a standalone
checkout, use the [SDK environment setup](../README.md#standalone-project-commands),
[local analysis commands](commands.md), and the [native test gate](tests.md).
The [rendering guide](rendering.md) covers the separately pinned Template stages.
Development proofs are opt-in and follow the capability boundaries in the
project's standalone setup.

The [authored standalone bootstrap repair](https://github.com/docxology/template_redacted_report/blob/669131e7b962a21ba5d85c2483dcd2d05566ccc0/CHANGELOG.md#L11-L24)
must survive source adoption; its historical record is not a fresh proof run.

```bash
uv run pytest projects/templates/template_redacted_report/tests \
  --cov=projects/templates/template_redacted_report/src --cov-fail-under=90
uv run python scripts/pipeline/stage_02_analysis.py --project templates/template_redacted_report
uv run python scripts/pipeline/stage_03_render.py --project templates/template_redacted_report
uv run python scripts/pipeline/stage_04_validate.py --project templates/template_redacted_report
uv run python scripts/audit/check_template_drift.py --project templates/template_redacted_report --strict
```

## Boundary rules

- Invented fixtures only; no restricted source material, targeting,
  collection, evasion, or surveillance operational guidance.
- Never hand-edit `output/`; regenerate from source through Stages 02-05.
- Keep optional development proofs separate from canonical release-review
  evidence and from any decision to publish.
