"""Contract tests for P01 — AI Product Spec Document deliverables."""

import os
import pathlib

import pytest

# Resolve paths relative to the project root (one level above tests/)
PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
DELIVERABLES = PROJECT_ROOT / "deliverables"


def test_prd_exists():
    """The learner must produce a PRD at deliverables/prd.md that is at least 2 000 characters."""
    prd_path = DELIVERABLES / "prd.md"
    assert prd_path.exists(), f"PRD not found at {prd_path}"
    content = prd_path.read_text(encoding="utf-8")
    assert len(content) >= 2000, (
        f"PRD is only {len(content)} characters — expected at least 2 000. "
        "Flesh out every section of the template."
    )


REQUIRED_SECTIONS = [
    "Problem Statement",
    "Target Users",
    "User Stories",
    "Success Metrics",
    "Technical Requirements",
]


def test_prd_has_required_sections():
    """The PRD must contain all mandatory section headings."""
    prd_path = DELIVERABLES / "prd.md"
    assert prd_path.exists(), f"PRD not found at {prd_path}"
    content = prd_path.read_text(encoding="utf-8")
    missing = [s for s in REQUIRED_SECTIONS if s not in content]
    assert not missing, (
        f"PRD is missing the following required sections: {', '.join(missing)}"
    )


def test_user_stories_count():
    """The learner must write at least 3 individual user-story files."""
    stories_dir = DELIVERABLES / "user_stories"
    assert stories_dir.is_dir(), (
        f"User stories directory not found at {stories_dir}"
    )
    story_files = list(stories_dir.glob("*.md"))
    assert len(story_files) >= 3, (
        f"Found only {len(story_files)} user-story file(s) — need at least 3."
    )
