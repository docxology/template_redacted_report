# manuscript - template_redacted_report

Minimal manuscript shell for sanitized release reports and redaction-audit methods.

## Repository-standard render path

`docs/manuscript/config.yaml` lists the canonical ordered section `files` for the docxology public-repository standard. Validate and render an offline Markdown/HTML edition with `python scripts/render_manuscript.py --root . --validate-only` and `python scripts/render_manuscript.py --root . --formats md,html`; rendered output and `render_manifest.json` go to `output/manuscript/` and are regenerable.
The sections listed in `docs/manuscript/config.yaml` render offline with `python scripts/render_manuscript.py --root . --formats md,html`; the repository manuscript README documents the template pipeline binding.

