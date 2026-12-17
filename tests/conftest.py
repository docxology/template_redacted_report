from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC = PROJECT_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


@pytest.fixture(scope="session")
def manuscript_dir() -> Path:
    from infrastructure.core.project_paths import resolve_source_manuscript_dir

    return resolve_source_manuscript_dir(PROJECT_ROOT)
