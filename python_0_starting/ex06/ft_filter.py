#!/usr/bin/env python3.10

def ft_filter(function, iterable):
    """
    Yield items from iterable for which function returns true.

    Args:
        function: A callable to test each item, or None to filter truthy items.
        iterable: The sequence to filter.

    Returns:
        A generator yielding filtered items.
    """
    iterator = iter(iterable)

    if function is None:
        return (item for item in iterator if item)

    return (item for item in iterator if function(item))
