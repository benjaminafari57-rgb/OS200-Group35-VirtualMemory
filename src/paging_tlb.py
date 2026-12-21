# Module 1: Paging and TLB
# Module owner: Afari Benjamin Nyameyie

def split_address(address, page_size):
    """Split a logical address into (page number, offset)."""
    page_number = address // page_size
    offset = address % page_size
    return page_number, offset


def translate(address, page_size, page_table):
    """Turn a logical address into a physical address using the page table.
    Returns (physical_address, page_fault)."""
    page, offset = split_address(address, page_size)

    if page not in page_table:        # page is not in RAM
        return None, True             # page fault

    frame = page_table[page]
    physical = frame * page_size + offset
    return physical, False

class TLB:
    """A small cache of page -> frame entries, with FIFO replacement."""

    def __init__(self, size):
        self.size = size
        self.entries = {}   # page: frame
        self.order = []     # pages in the order they were added
        self.hits = 0
        self.misses = 0

    def lookup(self, page):
        """Return the frame on a TLB hit, or None on a miss."""
        if page in self.entries:
            self.hits += 1
            return self.entries[page]
        self.misses += 1
        return None

    def add(self, page, frame):
        """Add an entry. If the TLB is full, remove the oldest one first."""
        if len(self.entries) >= self.size:
            oldest = self.order.pop(0)
            del self.entries[oldest]
        self.entries[page] = frame
        self.order.append(page)

if __name__ == "__main__":
    page_table = {0: 3, 1: 7, 2: 5, 4: 1}    # page: frame
    print(translate(3000, 1024, page_table))  # (6072, False)
    print(translate(5000, 1024, page_table))  # (1928, False)
    print(translate(3500, 1024, page_table))  # (None, True)

    tlb = TLB(2)
    print(tlb.lookup(2))   # None (miss)
    tlb.add(2, 5)
    print(tlb.lookup(2))   # 5 (hit)
    tlb.add(0, 3)
    tlb.add(4, 1)          # TLB full, so page 2 (oldest) is removed
    print(tlb.lookup(2))   # None (miss)
    print("hits:", tlb.hits, "misses:", tlb.misses)
