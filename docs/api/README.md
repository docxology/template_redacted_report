# Redacted report interfaces

The installed Python import is `redacted_report`. Its
[initializer](../../src/redacted_report/__init__.py) declares the exports
below. Run the specimen from the [prepared standalone checkout](../../README.md#standalone-project-commands).
The package ships checkout-local scripts and does not expose an HTTP service
or an installed console entry point.

## Python interfaces

| Area | Exports and behavior |
| --- | --- |
| Load report fixtures | [`load_release_fixture`, `ReleaseFixture`, `ReleaseInputError`](../../src/redacted_report/artifacts.py) parse a JSON fixture into typed segments, decisions, and approvals. The loader requires the canonical intelligence policy and its public ceiling. Missing files raise `FileNotFoundError`; invalid fixtures raise `ReleaseInputError`. |
| Public projections | [`build_public_release_artifacts`, `write_release_artifacts`, `PublicReleaseArtifacts`, `ReleaseArtifactPaths`, `AUDIT_SCHEMA`, `LEDGER_SCHEMA`](../../src/redacted_report/artifacts.py) produce the public audit and ledger. The writer takes an input path and output root and writes canonical JSON to `reports/redaction_audit.json` and `data/release_ledger.json` under that root. These projections omit source spans, narrative, review rationales, and reviewer identities. |
| Source and audit binding | [`build_manuscript_audit_binding`, `validate_manuscript_audit_binding`, `MANUSCRIPT_BINDING_SCHEMA`](../../src/redacted_report/artifacts.py) bind a manuscript file and supported audit payload by digest. Validation raises on schema or digest drift. |
| Domain records | [`RedactionSegment`, `RedactionDecision`, `RedactionFinding`, `ReleaseAudit`, `ReviewRecord`, `ReleaseGateReport`, `ResidualPattern`, `ClassificationTaxonomy`, `RedactionPolicy`](../../src/redacted_report/redaction.py) describe the material and decisions evaluated in memory. |
| Taxonomy and policy | [`intelligence_agency_taxonomy`, `intelligence_release_policy`, `law_enforcement_release_policy`, `public_records_release_policy`, `health_privacy_release_policy`, `declared_release_policies`, `DEFAULT_TAXONOMY`, `DEFAULT_POLICY`, `DEFAULT_RESIDUAL_PATTERNS`](../../src/redacted_report/redaction.py) supply specimen policies and defaults for the same engine. They do not establish real release authority. |
| In-memory review | [`audit_release_packet`, `redact_text`, `redacted_segments`, `build_release_packet`, `build_comprehensive_release_packet`, `evaluate_review_gate`, `detect_residual_risks`, `build_redaction_ledger`, `paragraph_audit_table`, `segment_hash_manifest`](../../src/redacted_report/redaction.py) check the decision and reviewer rules and derive outputs for review. The packet builders can contain narrative text. Treat their results as review material and use the public projection for serialization. |
| Report figures | [`FIGURE_SPECS`, `build_figure_registry`, `build_figures`](../../src/redacted_report/figures.py) define metadata and produce the two specimen PNG/SVG pairs and their registry. |
| Visual profiles and variants | [`RedactionVisualProfile`, `PDFBackgroundProfile`, `normalize_redaction_style`, `normalize_pdf_background`, `REDACTION_VISUAL_STYLES`, `PDF_BACKGROUND_MODES`, `SECURITY_METHODS`, `KMYTH_SEAL_ARTIFACTS`, `style_redaction_decisions`, `render_visual_redaction_text`, `visual_redacted_segments`, `build_visual_variant_matrix`, `expected_visual_variant_ids`, `expected_dev_variant_filenames`](../../src/redacted_report/visuals.py) define and describe the supported development proofs. |
| Proof writing and validation | [`write_dev_variant_pdfs`, `verify_dev_variant_outputs`, `evaluate_pixel_regression_gate`](../../src/redacted_report/visuals.py) write or verify development artifacts and assess pixel evidence. A missing raster tool or baseline yields an unavailable pixel gate. Keep proof variants separate from a public disclosure decision. |

## Commands and internal modules

The [command guide](../commands.md) documents the two allowlisted Stage 02
scripts and the separate development-proof commands. The [implementation
map](../implementation.md) identifies the renderer, profile, metadata, and
toolchain modules. The [manuscript guide](../rendering.md) covers the pinned
Template integration. Publication and human release approval remain
separate from these local APIs and checks.

## Generated API index

`docs/api/index.md` is generated from the package source under `src/` by
`scripts/build_api_docs.py --write` (Python AST, no imports). Verify freshness
with `python scripts/build_api_docs.py --check`; never hand-edit the generated
index.

