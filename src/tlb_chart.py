# Module 1: Paging and TLB - chart of results
# Module owner: Afari Benjamin Nyameyie

import os
import sys

import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(__file__))
from paging_tlb import TLB, load_input, translate_with_tlb, tlb_stats

FILES = ["data/normal.json", "data/small.json", "data/edge_case.json"]


def run_file(path):
    """Run one test file and return (hits, misses, hit_ratio, eat)."""
    data, page_table = load_input(path)
    tlb = TLB(data["tlb_size"])
    for address in data["addresses"]:
        translate_with_tlb(address, data["page_size"], page_table, tlb)
    ratio, eat = tlb_stats(tlb, data["tlb_time"], data["mem_time"])
    return tlb.hits, tlb.misses, ratio, eat


if __name__ == "__main__":
    names, hits, misses, eats = [], [], [], []
    for path in FILES:
        h, m, ratio, eat = run_file(path)
        names.append(os.path.basename(path).replace(".json", ""))
        hits.append(h)
        misses.append(m)
        eats.append(eat)
        print(f"{names[-1]:10}  hits={h}  misses={m}  ratio={ratio:.2f}  EAT={eat:.2f} ns")

    fig, (left, right) = plt.subplots(1, 2, figsize=(10, 4))

    x = range(len(names))
    left.bar([i - 0.2 for i in x], hits, width=0.4, label="TLB hits")
    left.bar([i + 0.2 for i in x], misses, width=0.4, label="TLB misses")
    left.set_xticks(list(x))
    left.set_xticklabels(names)
    left.set_ylabel("Count")
    left.set_title("TLB hits vs misses")
    left.legend()

    right.bar(names, eats)
    right.set_ylabel("Effective access time (ns)")
    right.set_title("EAT per test file")

    plt.tight_layout()
    plt.savefig("tlb_results.png")
    print("Chart saved as tlb_results.png")
    plt.show()
