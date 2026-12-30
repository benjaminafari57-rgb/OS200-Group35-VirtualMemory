"""Unit tests for Module 2 (expected page fault counts)."""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from page_replacement import compare_algorithms, load_input  # noqa: E402


@pytest.mark.parametrize("name, expected", [
    ("pages_normal", {"FIFO": 15, "LRU": 12, "Optimal": 9, "Clock": 14}),
    ("pages_small", {"FIFO": 9, "LRU": 10, "Optimal": 7, "Clock": 9}),
    ("pages_edge_case", {"FIFO": 3, "LRU": 3, "Optimal": 3, "Clock": 3}),
])
def test_page_faults(name, expected):
    pages, frames = load_input(ROOT / "data" / f"{name}.json")
    results = compare_algorithms(pages, frames)
    assert {k: v["page_faults"] for k, v in results.items()} == expected


def test_rejects_zero_frames():
    with pytest.raises(ValueError):
        compare_algorithms([1, 2, 3], 0)
