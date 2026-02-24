#!/usr/bin/env python3.10

def count_in_list(lst, element) -> int:
    """
    Count the number of occurrences of an element in a list.

    Args:
        lst: The list to search in.
        element: The element to count.

    Returns:
        The number of times element appears in lst.
    """
    return lst.count(element)
