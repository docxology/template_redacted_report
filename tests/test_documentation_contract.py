"""Documentation contracts that must stay synchronized with project metadata."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def _sdk_pin() -> str:
    metadata = tomllib.loads((PROJECT_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    for dependency in metadata["project"]["dependencies"]:
        if dependency.startswith("research-project-template=="):
            return dependency
    raise AssertionError("pyproject.toml is missing a pinned research-project-template dependency")


def test_rendering_docs_match_pyproject_sdk_pin() -> None:
    rendering = (PROJECT_ROOT / "docs" / "rendering.md").read_text(encoding="utf-8")

    assert _sdk_pin() in rendering
    assert not re.search(r"research-project-template==(?!5\.3\.0\b)", rendering)


def test_example_config_uses_standalone_repository_url() -> None:
    example = yaml.safe_load((PROJECT_ROOT / "docs" / "manuscript" / "config.yaml.example").read_text(encoding="utf-8"))

    assert example["publication"]["repository_url"] == "https://github.com/docxology/template_redacted_report"


def test_stage_two_script_docs_list_both_normal_scripts() -> None:
    scripts = ["01_generate_release_artifacts.py", "02_build_figures.py"]
    for relative in ("scripts/README.md", "scripts/AGENTS.md"):
        text = (PROJECT_ROOT / relative).read_text(encoding="utf-8")
        positions = [text.index(script) for script in scripts]
        assert positions == sorted(positions), f"{relative} does not list the Stage 02 scripts in order"
        assert "only normal" not in text
        assert "one normal analysis entrypoint" not in text
