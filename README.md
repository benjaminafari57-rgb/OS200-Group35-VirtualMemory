# OS200 Group 35 – Virtual Memory Simulator

Operating Systems group project (Valley View University, Fall 2026), **Option 3: Virtual memory simulator**.

We are a group of two, so we built two modules plus the comparison, as the brief allows.

## Team and module owners

| Member | Index number | GitHub | Module |
|---|---|---|---|
| Afari Benjamin Nyameyie | 224CS02001290 | benjaminafari57-rgb | Module 1: Paging address translation with a TLB |
| Agyepong Princess Ohenewaa | 225CS02000203 | princessagyepong | Module 2: Page replacement (FIFO, LRU, Optimal, Clock) |

Benjamin uses a personal email (benjaminafari57@gmail.com) for his commits because no student email was issued.

## Requirements

- Python 3.10 or newer
- matplotlib and pytest

```
pip install matplotlib pytest
```

## Project layout

```
data/                     JSON test inputs
  normal/small/edge_case.json         Module 1
  pages_normal/small/edge_case.json   Module 2
src/
  paging_tlb.py           Module 1: address split, page table, TLB, hit ratio, EAT
  tlb_chart.py            Module 1: chart of TLB hits, misses and EAT
  page_replacement.py     Module 2: FIFO, LRU, Optimal, Clock + chart
tests/
  test_paging_tlb.py          Unit tests for Module 1
  test_page_replacement.py    Unit tests for Module 2
```

## Module 1: Paging and TLB

Translates logical addresses to physical addresses:

1. page number = address // page size, offset = address % page size
2. check the TLB first (hit or miss); on a miss, check the page table and add the entry to the TLB (FIFO replacement when full)
3. if the page is not in the page table, report a page fault
4. physical address = frame × page size + offset

Metrics: TLB hits, misses, hit ratio and effective access time,
EAT = h(t + m) + (1 − h)(t + 2m).

### Run

```
python src/paging_tlb.py data/normal.json
python src/paging_tlb.py data/small.json
python src/paging_tlb.py data/edge_case.json
```

Change parameters while running:

```
python src/paging_tlb.py data/normal.json --tlb-size 1
python src/paging_tlb.py data/normal.json --page-size 512
```

Draw the chart (also saved as `tlb_results.png`):

```
python src/tlb_chart.py
```

### Results (default settings)

| Test file | TLB size | Hits | Misses | Hit ratio | EAT (ns) |
|---|---|---|---|---|---|
| normal | 2 | 2 | 3 | 0.40 | 180.00 |
| small | 3 | 4 | 3 | 0.57 | 152.86 |
| edge_case | 1 | 2 | 4 | 0.33 | 186.67 |

## Module 2: Page replacement

Simulates four algorithms on the same reference string and shows each step:

- FIFO: replaces the page that has been in memory longest
- LRU: replaces the page not used for the longest time
- Optimal: replaces the page whose next use is farthest away
- Clock: gives a page a second chance if its reference bit is 1

### Run

```
python src/page_replacement.py data/pages_normal.json
python src/page_replacement.py data/pages_small.json
python src/page_replacement.py data/pages_edge_case.json
python src/page_replacement.py data/pages_normal.json --frames 4
```

A bar chart of page faults is shown and saved as `page_replacement_results.png`.

### Results (page faults)

| Test file | Frames | FIFO | LRU | Optimal | Clock |
| --------- | ------ | ---- | --- | ------- | ----- |
| normal    | 3      | 15   | 12  | 9       | 14    |
| small     | 3      | 9    | 10  | 7       | 9     |
| edge_case | 1      | 3    | 3   | 3       | 3     |

## Tests

```
python -m pytest
```

All 9 tests (5 for Module 1, 4 for Module 2) check hand-worked answers from class.

## Input format

```json
{
  "page_size": 1024,
  "tlb_size": 2,
  "tlb_time": 20,
  "mem_time": 100,
  "page_table": {"0": 3, "1": 7, "2": 5, "4": 1},
  "addresses": [3000, 2100, 5000, 3000, 3500]
}
```

## Use of AI

AI tools (Claude) were used for learning the concepts, for step-by-step guidance and for parts of the code and test files. Each member can explain all of the code. See the report for details.
