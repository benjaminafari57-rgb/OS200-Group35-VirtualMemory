# Module 1: Paging and TLB
# Module owner: Afari Benjamin Nyameyie

def split_address(address, page_size):
    """Split a logical address into (page number, offset)."""
    page_number = address // page_size
    offset = address % page_size
    return page_number, offset


if __name__ == "__main__":
    print(split_address(3000, 1024))