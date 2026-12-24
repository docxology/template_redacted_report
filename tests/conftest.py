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
    """Resolve the tracked manuscript for standalone and monorepo checkouts."""
    for candidate in (PROJECT_ROOT / "docs" / "manuscript", PROJECT_ROOT / "manuscript"):
        if candidate.is_dir():
            return candidate
    raise AssertionError("tracked manuscript directory not found")
