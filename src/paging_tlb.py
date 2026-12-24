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


def translate_with_tlb(address, page_size, page_table, tlb):
    """Translate an address, checking the TLB first.
    Returns (physical_address, result)."""
    page, offset = split_address(address, page_size)

    frame = tlb.lookup(page)
    if frame is not None:                      # TLB hit
        return frame * page_size + offset, "TLB hit"

    if page not in page_table:                 # not in RAM
        return None, "page fault"

    frame = page_table[page]                   # TLB miss: use the page table
    tlb.add(page, frame)
    return frame * page_size + offset, "TLB miss"


def tlb_stats(tlb, tlb_time, mem_time):
    """Return (hit_ratio, effective_access_time).
    EAT = h*(t+m) + (1-h)*(t+2m)"""
    total = tlb.hits + tlb.misses
    hit_ratio = tlb.hits / total if total > 0 else 0
    eat = (hit_ratio * (tlb_time + mem_time)
           + (1 - hit_ratio) * (tlb_time + 2 * mem_time))
    return hit_ratio, eat


if __name__ == "__main__":
    page_table = {0: 3, 1: 7, 2: 5, 4: 1}    # page: frame
    tlb = TLB(2)

    for address in [3000, 2100, 5000, 3000, 3500]:
        physical, result = translate_with_tlb(address, 1024, page_table, tlb)
        print(address, "->", physical, result)

    print("hits:", tlb.hits, "misses:", tlb.misses)

    ratio, eat = tlb_stats(tlb, tlb_time=20, mem_time=100)
    print("hit ratio:", ratio)
    print("EAT (ns):", eat)