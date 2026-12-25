# Render and validate the report

## Prepare an isolated report checkout

Use a disposable clone of this standalone repository for a fresh render.
The tracked `output/` tree contains historical snapshots. Move it out of
the disposable checkout before generating new evidence. Keep the original
checkout and the retained snapshots available for comparison. The numbered
report sections live in [`docs/manuscript/`](manuscript/README.md).

Install Git, uv, Python 3.14 or 3.15, Pandoc 3.14, and XeLaTeX. The slide
renderer uses the Pandoc Lua caption API. From the pinned Template checkout
below, `bash scripts/shell/setup-system-deps.sh --check` checks the system
tools without installing them.

Prepare the [standalone project environment](../README.md#standalone-project-commands)
with the genuine `research-project-template==5.3.0` wheel required by
[`pyproject.toml`](../pyproject.toml). Use a wheel built from a reviewed
Template source revision with that package version. Set
`TEMPLATE_SDK_WHEEL` to its absolute path. The editable
`../../..` source in the lock is for the monorepo layout.

From the disposable report checkout after preparing its environment, use an
unused path beside it to retain the historical output:

```bash
(
set -eu
prior_output="$(pwd -P)/../redacted-report-prior-output"
test ! -e "$prior_output"
test ! -L "$prior_output"
mv output "$prior_output"
.venv/bin/python scripts/01_generate_release_artifacts.py
.venv/bin/python scripts/02_build_figures.py
.venv/bin/python -I -m infrastructure.validation.cli prerender docs/manuscript --repo-root .
)
```

The first generator writes `output/reports/redaction_audit.json` and
`output/data/release_ledger.json`. The second writes the two report figures
and their registry in `output/figures/`. The SDK pre-render check uses the
standalone manuscript directory explicitly.

## Run the pinned Template renderer

Register the disposable report checkout as a working project in a separate
Template clone. Use an unused sibling path for the renderer checkout. From
the report checkout, run:

```bash
(
set -eu
report_root="$(pwd -P)"
git clone https://github.com/docxology/template.git ../template-renderer
cd ../template-renderer
git checkout --detach 87704feae0a4490ef7dad9c931d268e8c30273c2
uv sync --locked --no-dev --python 3.14
mkdir -p projects/working
ln -s "$report_root" projects/working/template_redacted_report
uv run --no-sync python scripts/pipeline/stage_03_render.py --project working/template_redacted_report --skip-manuscript-hydration
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project working/template_redacted_report
)
```

The report uses the checked-in manuscript and the native outputs generated
above. `--skip-manuscript-hydration` skips Template's manuscript-variable
preparation step. Stage 04 runs separately against the rendered report.

Stage 03 writes to the report checkout. Check the combined
`output/pdf/template_redacted_report_combined.pdf` and `output/web/index.html`
for the abstract, methods, results, references, and both
generated figures. Section slide PDFs are in `output/slides/`. Stage 04 writes
`output/reports/validation_report.json` and
`output/reports/rendered_provenance.json`. The provenance report identifies the
numbered sections under `docs/manuscript/` that the renderer consumed.
These outputs are evidence for the rendered revision. Release approval
remains separate.

See the pinned [project integration guide](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/projects/README.md#L208-L223),
[manuscript resolver](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/infrastructure/core/project_paths.py#L59-L75),
and [stage commands](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/docs/RUN_GUIDE.md#L563-L574).
