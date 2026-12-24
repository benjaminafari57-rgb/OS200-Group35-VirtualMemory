# Unit tests for Module 1: Paging and TLB
# Module owner: Afari Benjamin Nyameyie

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from paging_tlb import split_address, translate, TLB, translate_with_tlb, tlb_stats


def test_split_address():
    # Hand-worked: 3000 // 1024 = 2, 3000 % 1024 = 952
    assert split_address(3000, 1024) == (2, 952)


def test_translate_hand_worked():
    # Hand-worked: page 2 -> frame 5, so 5*1024 + 952 = 6072
    page_table = {2: 5, 4: 1}
    assert translate(3000, 1024, page_table) == (6072, False)
    assert translate(5000, 1024, page_table) == (1928, False)


def test_page_fault():
    # Page 3 is not in the page table
    assert translate(3500, 1024, {2: 5}) == (None, True)


def test_tlb_fifo_replacement():
    tlb = TLB(2)
    tlb.add(2, 5)
    tlb.add(0, 3)
    tlb.add(4, 1)                  # full, so page 2 (oldest) is removed
    assert tlb.lookup(2) is None
    assert tlb.lookup(4) == 1


def test_hit_ratio_and_eat():
    page_table = {0: 3, 1: 7, 2: 5, 4: 1}
    tlb = TLB(2)
    for address in [3000, 2100, 5000, 3000, 3500]:
        translate_with_tlb(address, 1024, page_table, tlb)
    ratio, eat = tlb_stats(tlb, tlb_time=20, mem_time=100)
    # Hand-worked: 2 hits / 5 = 0.4, EAT = 0.4*120 + 0.6*220 = 180
    assert ratio == 0.4
    assert abs(eat - 180.0) < 1e-9
