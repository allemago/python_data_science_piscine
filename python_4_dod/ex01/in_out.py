#!/usr/bin/env python3


def square(x: int | float) -> int | float:
    """Return the square of x.

    Args:
        x: A numeric value.

    Returns:
        The square of x (x ** 2).
    """
    return x**2


def pow(x: int | float) -> int | float:
    """Return x raised to the power of x.

    Args:
        x: A numeric value.

    Returns:
        x raised to the power of x (x ** x).
    """
    return x**x


def outer(x: int | float, function) -> object:
    """Return a closure that applies function to x cumulatively.

    Args:
        x: Initial numeric value.
        function: A callable that takes a number and returns a number.

    Returns:
        A closure function that applies function to x on each call.
    """
    if not isinstance(x, (int, float)):
        raise TypeError("x must be a number.")

    if not callable(function):
        raise TypeError("function is not callable.")

    count = x

    def inner() -> float:
        """Apply function to count and update the stored value.

        Returns:
            The result of applying function to the current count.
        """
        nonlocal count
        count = function(count)
        return count

    return inner
