#!/usr/bin/env python3

import numpy as np


def are_all_lists(family: list) -> bool:
    """
    Check if the input is a list containing only list elements.

    Args:
        family: The object to check.

    Returns:
        True if family is a list of lists, False otherwise.
    """
    if not isinstance(family, list):
        return False
    return all(isinstance(i, list) for i in family)


def slice_me(family: list, start: int, end: int) -> list:
    """
    Slice a 2D list and print the shape before and after slicing.

    Args:
        family: A 2D list (list of lists) to slice.
        start: Starting index for the slice.
        end: Ending index for the slice.

    Returns:
        The sliced 2D list from start to end.
    """
    if not are_all_lists(family):
        raise TypeError("family must be a list containing only list elements")

    same_len = all(len(family[0]) == len(i) for i in family)
    if not same_len:
        raise ValueError("all lists must have the same length")

    np_array = np.array(family)
    print(f"My shape is : {np_array.shape}")

    sliced_array = np_array[start:end]
    print(f"My new shape is : {sliced_array.shape}")

    return sliced_array.tolist()
