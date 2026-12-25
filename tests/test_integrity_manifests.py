"""Integrity manifest checks paired with crafted negative controls."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_MANIFEST = PROJECT_ROOT / "output" / "reports" / "artifact_manifest.json"


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _manifest_problems(entries: dict[str, object], root: Path) -> list[str]:
    problems: list[str] = []
    for relative, meta in entries.items():
        expected = meta["sha256"] if isinstance(meta, dict) else meta
        path = root / relative
        if not path.is_file():
            problems.append(f"{relative}: missing")
        elif _sha256(path) != expected:
            problems.append(f"{relative}: sha256 mismatch")
    return problems


def _output_manifest_problems(entries: list[dict[str, object]], root: Path) -> list[str]:
    problems: list[str] = []
    for entry in entries:
        relative = str(entry["path"])
        path = root / relative
        if not path.is_file():
            problems.append(f"{relative}: missing")
            continue
        if path.stat().st_size != entry["size_bytes"]:
            problems.append(f"{relative}: size mismatch")
        if _sha256(path) != entry["sha256"]:
            problems.append(f"{relative}: sha256 mismatch")
    return problems


def test_tracked_template_manifests_match_working_tree() -> None:
    for name in (".template-export.json", ".template-publication-tree.json"):
        payload = json.loads((PROJECT_ROOT / name).read_text(encoding="utf-8"))
        assert payload["files"], f"{name} is empty"
        assert _manifest_problems(payload["files"], PROJECT_ROOT) == []


def test_output_artifact_manifest_matches_output_tree() -> None:
    payload = json.loads(OUTPUT_MANIFEST.read_text(encoding="utf-8"))

    assert payload["entries"]
    assert _output_manifest_problems(payload["entries"], PROJECT_ROOT) == []
    assert payload.get("issues") == []


def test_manifest_verifier_detects_changed_and_missing_files(tmp_path: Path) -> None:
    tracked = tmp_path / "kept.txt"
    tracked.write_text("before", encoding="utf-8")
    entries = {"kept.txt": _sha256(tracked), "gone.txt": "0" * 64}

    missing = _manifest_problems(entries, tmp_path)
    tracked.write_text("after", encoding="utf-8")
    changed = _manifest_problems(entries, tmp_path)

    assert any("gone.txt: missing" in problem for problem in missing)
    assert any("kept.txt: sha256 mismatch" in problem for problem in changed)


def test_output_manifest_verifier_detects_size_and_hash_drift(tmp_path: Path) -> None:
    artifact = tmp_path / "artifact.json"
    artifact.write_text("{}", encoding="utf-8")
    entry = {
        "path": "artifact.json",
        "sha256": "0" * 64,
        "size_bytes": artifact.stat().st_size + 1,
    }

    problems = _output_manifest_problems([entry], tmp_path)

    assert any("size mismatch" in problem for problem in problems)
    assert any("sha256 mismatch" in problem for problem in problems)
