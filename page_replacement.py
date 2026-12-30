"""
Module 2: Page Replacement Simulator
Algorithms: FIFO, LRU, Optimal and Clock (Second Chance).

Run:
    python src/page_replacement.py data/pages_normal.json
    python src/page_replacement.py data/pages_normal.json --frames 4
"""

from __future__ import annotations

import argparse
import json
from typing import Any, Dict, List, Optional, Tuple


def _validate(reference_string: List[int], frame_count: int) -> None:
    if not isinstance(reference_string, (list, tuple)) or not reference_string:
        raise ValueError("Enter a non-empty list of page references.")
    if not isinstance(frame_count, int) or frame_count < 1:
        raise ValueError("The number of frames must be a positive integer.")
    if any(not isinstance(page, int) for page in reference_string):
        raise ValueError("Page references must be integers.")


def _make_result(name: str, trace: List[Dict[str, Any]]) -> Dict[str, Any]:
    faults = sum(1 for step in trace if step["status"] == "FAULT")
    hits = len(trace) - faults
    total = len(trace)
    return {
        "algorithm": name,
        "trace": trace,
        "page_faults": faults,
        "page_hits": hits,
        "references": total,
        "fault_rate": (faults / total * 100) if total else 0.0,
        "hit_rate": (hits / total * 100) if total else 0.0,
    }


def fifo(reference_string: List[int], frame_count: int) -> Dict[str, Any]:
    """First-In, First-Out: replace the page that entered memory earliest."""
    _validate(reference_string, frame_count)
    frames: List[Optional[int]] = [None] * frame_count
    pointer = 0
    trace = []

    for page in reference_string:
        before = frames.copy()
        if page in frames:
            status, replaced = "HIT", None
        else:
            status = "FAULT"
            replaced = frames[pointer]
            frames[pointer] = page
            pointer = (pointer + 1) % frame_count

        trace.append({
            "page": page, "frames_before": before,
            "frames_after": frames.copy(), "status": status,
            "replaced": replaced,
        })

    return _make_result("FIFO", trace)


def lru(reference_string: List[int], frame_count: int) -> Dict[str, Any]:
    """Least Recently Used: replace the page unused for the longest time."""
    _validate(reference_string, frame_count)
    frames: List[Optional[int]] = [None] * frame_count
    last_used: Dict[int, int] = {}
    trace = []

    for index, page in enumerate(reference_string):
        before = frames.copy()
        replaced = None

        if page in frames:
            status = "HIT"
        else:
            status = "FAULT"
            if None in frames:
                slot = frames.index(None)
            else:
                victim = min(
                    (p for p in frames if p is not None),
                    key=lambda p: last_used[p]
                )
                slot = frames.index(victim)
                replaced = victim
            frames[slot] = page

        last_used[page] = index
        trace.append({
            "page": page, "frames_before": before,
            "frames_after": frames.copy(), "status": status,
            "replaced": replaced,
        })

    return _make_result("LRU", trace)


def optimal(reference_string: List[int], frame_count: int) -> Dict[str, Any]:
    """Optimal: replace the resident page whose next use is farthest away."""
    _validate(reference_string, frame_count)
    frames: List[Optional[int]] = [None] * frame_count
    trace = []

    for index, page in enumerate(reference_string):
        before = frames.copy()
        replaced = None

        if page in frames:
            status = "HIT"
        else:
            status = "FAULT"
            if None in frames:
                slot = frames.index(None)
            else:
                future = reference_string[index + 1:]
                next_use = {}
                for resident in frames:
                    try:
                        next_use[resident] = future.index(resident)
                    except ValueError:
                        next_use[resident] = float("inf")

                victim = max(frames, key=lambda p: next_use[p])
                slot = frames.index(victim)
                replaced = victim
            frames[slot] = page

        trace.append({
            "page": page, "frames_before": before,
            "frames_after": frames.copy(), "status": status,
            "replaced": replaced,
        })

    return _make_result("Optimal", trace)


def clock(reference_string: List[int], frame_count: int) -> Dict[str, Any]:
    """
    Clock / Second Chance:
    Each frame has a reference bit. A hit sets its bit to 1.
    On a fault, the hand clears 1 bits and replaces the first 0 bit.
    """
    _validate(reference_string, frame_count)
    frames: List[Optional[int]] = [None] * frame_count
    bits = [0] * frame_count
    hand = 0
    trace = []

    for page in reference_string:
        before = frames.copy()
        replaced = None

        if page in frames:
            status = "HIT"
            bits[frames.index(page)] = 1
        else:
            status = "FAULT"
            while frames[hand] is not None and bits[hand] == 1:
                bits[hand] = 0
                hand = (hand + 1) % frame_count

            replaced = frames[hand]
            frames[hand] = page
            bits[hand] = 1
            hand = (hand + 1) % frame_count

        trace.append({
            "page": page, "frames_before": before,
            "frames_after": frames.copy(), "reference_bits": bits.copy(),
            "hand_after": hand, "status": status, "replaced": replaced,
        })

    return _make_result("Clock", trace)


def compare_algorithms(
    reference_string: List[int], frame_count: int
) -> Dict[str, Dict[str, Any]]:
    """Run all four algorithms on exactly the same input."""
    _validate(reference_string, frame_count)
    return {
        "FIFO": fifo(reference_string, frame_count),
        "LRU": lru(reference_string, frame_count),
        "Optimal": optimal(reference_string, frame_count),
        "Clock": clock(reference_string, frame_count),
    }


def print_comparison(reference_string: List[int], frame_count: int) -> None:
    """Print a readable terminal comparison and step-by-step trace."""
    results = compare_algorithms(reference_string, frame_count)
    print(f"\nReference string: {reference_string}")
    print(f"Number of frames: {frame_count}\n")

    for name, result in results.items():
        print(f"--- {name} ---")
        print("Page\tFrames after\tStatus\tReplaced")
        for step in result["trace"]:
            frame_view = [
                "-" if value is None else str(value)
                for value in step["frames_after"]
            ]
            replaced = "-" if step["replaced"] is None else step["replaced"]
            print(
                f'{step["page"]}\t{frame_view}\t'
                f'{step["status"]}\t{replaced}'
            )
        print(
            f'Page faults: {result["page_faults"]} | '
            f'Page hits: {result["page_hits"]} | '
            f'Fault rate: {result["fault_rate"]:.2f}%\n'
        )


def load_input(path: str) -> Tuple[List[int], int]:
    """Read the reference string and number of frames from a JSON file."""
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    return data["reference_string"], data["frames"]


def save_chart(
    results: Dict[str, Dict[str, Any]],
    path: str = "page_replacement_results.png",
) -> None:
    """Save and show a bar chart of page faults for each algorithm."""
    import matplotlib.pyplot as plt

    faults = [result["page_faults"] for result in results.values()]
    bars = plt.bar(list(results), faults)
    plt.bar_label(bars)
    plt.title("Page faults by algorithm")
    plt.ylabel("Page faults")
    plt.savefig(path)
    plt.show()


def main() -> None:
    parser = argparse.ArgumentParser(description="Page replacement simulator")
    parser.add_argument("input_file", help="JSON test input")
    parser.add_argument("--frames", type=int, help="override number of frames")
    args = parser.parse_args()

    pages, frames = load_input(args.input_file)
    if args.frames is not None:
        frames = args.frames

    print_comparison(pages, frames)
    save_chart(compare_algorithms(pages, frames))


if __name__ == "__main__":
    main()
