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
