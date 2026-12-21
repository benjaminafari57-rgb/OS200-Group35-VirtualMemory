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


if __name__ == "__main__":
    page_table = {0: 3, 1: 7, 2: 5, 4: 1}    # page: frame
    print(translate(3000, 1024, page_table))  # (6072, False)
    print(translate(5000, 1024, page_table))  # (1928, False)
    print(translate(3500, 1024, page_table))  # (None, True)