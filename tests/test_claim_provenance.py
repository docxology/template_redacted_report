"""Claim-ledger provenance checks for standalone and external claims."""

from __future__ import annotations

import json
import re
from pathlib import Path

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CLAIM_LEDGER = PROJECT_ROOT / "data" / "claim_ledger.yaml"
EVIDENCE_REGISTRY = PROJECT_ROOT / "output" / "reports" / "evidence_registry.json"
_REVISION = re.compile(r"^[0-9a-f]{7,64}$")


def _claim_problems(claims: list[dict[str, object]], root: Path) -> list[str]:
    problems: list[str] = []
    for claim in claims:
        claim_id = str(claim.get("claim_id", "?"))
        freshness = str(claim.get("freshness", "active") or "active").lower()
        artifact_path = str(claim.get("artifact_path", "") or "")
        external = bool(claim.get("external_source")) or claim.get("availability") == "unavailable_local"
        if artifact_path:
            target = (root / artifact_path).resolve()
            if root.resolve() not in target.parents or not target.is_file():
                problems.append(f"{claim_id}: local artifact_path is missing or outside the repository: {artifact_path}")
        elif freshness == "active" and not external:
            problems.append(f"{claim_id}: active claim has no local artifact_path")
        if external:
            if not _REVISION.fullmatch(str(claim.get("source_revision", ""))):
                problems.append(f"{claim_id}: external claim lacks a pinned source_revision")
            if not str(claim.get("source_url", "")).startswith("https://github.com/"):
                problems.append(f"{claim_id}: external claim lacks a GitHub source_url")
            if artifact_path:
                problems.append(f"{claim_id}: external claim must not declare a local artifact_path")
    return problems


def test_claim_ledger_paths_resolve_or_declare_external_status() -> None:
    claims = yaml.safe_load(CLAIM_LEDGER.read_text(encoding="utf-8"))["claims"]

    assert _claim_problems(claims, PROJECT_ROOT) == []


def test_claim_ledger_check_fails_on_active_missing_local_artifact() -> None:
    claims = [{"claim_id": "broken", "freshness": "active", "artifact_path": "infrastructure/missing.py"}]

    problems = _claim_problems(claims, PROJECT_ROOT)

    assert any("missing or outside the repository" in problem for problem in problems)


def test_claim_ledger_check_fails_on_unpinned_external_claim() -> None:
    claims = [{"claim_id": "unpinned", "freshness": "inactive", "external_source": True}]

    problems = _claim_problems(claims, PROJECT_ROOT)

    assert any("source_revision" in problem for problem in problems)


def test_evidence_registry_does_not_present_external_proxy_claims_as_active_local_facts() -> None:
    payload = json.loads(EVIDENCE_REGISTRY.read_text(encoding="utf-8"))
    active_proxy_facts = [
        fact
        for fact in payload["sample_facts"]
        if "swtpm_mssim_proxy" in str(fact.get("source", "")) and fact.get("active")
    ]

    assert active_proxy_facts == []
    assert payload["source_tiers"].get("external_reference") == 7
