# Release-audit implementation

The package in [`src/redacted_report/`](../src/redacted_report/) audits redaction decisions, classification ceilings, source controls, taxonomy normalization, sanitized release packets, source-safe ledgers, segment hashes, reviewer gates, paragraph tables, and mosaic risk.

`artifacts.py` turns `data/example_segments.json` into typed domain records,
builds the comprehensive packet in memory under the declared intelligence
policy, and exports a text-free audit plus hashed ledger. The serializer uses
sorted-key JSON with a final newline for byte-deterministic reruns.

`figures.py` owns the two manuscript figures and their registry.
`scripts/02_build_figures.py` calls that module to write PNG and SVG pairs
and the registry under `output/figures/`.

`visuals.py` is the separate development PDF interface.
`_proof_renderer.py` renders those PDFs, `profiles.py` supplies their
visual settings, and `publication_meta.py` resolves their byline. See the
[export and serialization contracts](api/README.md).
