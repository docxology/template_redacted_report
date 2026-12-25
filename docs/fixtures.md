# Invented release fixture

The tracked [example fixture](../data/example_segments.json) uses invented
segments, decisions, and review records. Use invented or cleared material
in public forks. Keep restricted source text out of the repository.

`load_release_fixture()` converts the JSON to typed records and checks the
relationships among them. The demonstration loader requires
`intelligence_release_review` and its matching public ceiling. It requires
public-safe identifiers for segments, controls, review roles, reviewer
identifiers, and release authority, and it uses the literal `[REDACTED]`
replacement. A missing input file raises `FileNotFoundError`. Invalid JSON or
fixture records raise `ReleaseInputError`.

The audit package exposes [additional declared policies](api/README.md)
for cleared typed inputs. The demonstration loader keeps its fixed policy.
A fork using another policy must supply a loader that implements its own
review contract and pass the typed records and policy to the audit engine.
