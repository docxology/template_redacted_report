# Analysis and development proof commands

Run these scripts from the repository root after activating the [standalone SDK environment](../README.md#standalone-project-commands). The monorepo Stage 03/04
render/validate stages and the drift checker live in
[docxology/template](https://github.com/docxology/template); this standalone
repository ships the audit engine and the development visual-proof scripts.

## Canonical Stage 02 analysis

`docs/manuscript/config.yaml` allowlists the two normal analysis entrypoints:

```bash
python scripts/01_generate_release_artifacts.py
python scripts/02_build_figures.py
```

`01_generate_release_artifacts.py` delegates to
`redacted_report.write_release_artifacts()`. It reads
`data/example_segments.json` and writes only
`output/reports/redaction_audit.json` and
`output/data/release_ledger.json`. Both files are canonical JSON and exclude
source text. The script accepts `--input` and `--output-root` for fixture
testing. `02_build_figures.py` writes the two PNG/SVG pairs and
`output/figures/figure_registry.json`. Use `--output-dir` to select another figure directory.

## Development visual matrix

The development proofs cover blackout, whiteout, grayout, and blur treatments
on white, gray, black, and blurred backgrounds. The blur background subdues
non-redacted context while leaving spans treated by the selected redaction
style. Proof generation is an explicit opt-in separate from Stage 02.

`generate_dev_variants.py` creates the development proof matrix for every
redaction style and PDF background combination and writes
`output/dev/redaction_variants/variant_matrix.json`. To generate and verify the 16 plain
development PDFs in a separate directory, run both commands with the same selection.

```bash
python scripts/generate_dev_variants.py --no-steganography --output-dir output/dev/plain
python scripts/verify_dev_variants.py --no-steganography --input-dir output/dev/plain
```

The verifier checks each base PDF against the matrix and rejects missing or
unexpected files. Without the flag it requires the provenance-enabled matrix,
even if the input declares plain proofs. Base-only verification cannot be
combined with `--require-kmyth-sidecars`.

Kmyth TPM sidecar sealing is optional and disabled by default. Use `--with-kmyth` to request sealing with tools on `PATH`, `--kmyth-binary-dir <path-to-kmyth-bin>` to pin a specific build, or `--require-kmyth` when missing tools or failed sealing should block generation.

With the Template SDK provenance capability installed, generate the
provenance-enabled matrix using the default invocation, then verify that
matrix. The smoke option requires Poppler `pdftoppm` on PATH.

```bash
python scripts/generate_dev_variants.py
python scripts/verify_dev_variants.py --render-smoke
```

In the default mode the verifier enforces the stable `redaction_on_background.pdf`, `redaction_on_background_steganography.pdf`, and `redaction_on_background.hashes.json` filenames for all 16 visual combinations, checks matrix hashes, opens every PDF, and optionally rasterizes page 1 of every PDF with Poppler. For Kmyth-enabled runs, add `--require-kmyth-sidecars` to require both `.ski` sidecars for every variant.
