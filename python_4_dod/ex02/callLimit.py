#!/usr/bin/env python3

from typing import Any


def callLimit(limit: int):
    """Decorator that limits the number of times a function can be called.

    Args:
        limit: Maximum number of allowed calls.

    Returns:
        A decorator function that enforces the call limit.
    """
    if not isinstance(limit, (int, float)):
        raise TypeError("limit must be a number.")

    count = 0

    def callLimiter(function):
        """Wrap a function with call limit enforcement.

        Args:
            function: The function to wrap.

        Returns:
            A wrapped function that tracks and limits calls.
        """
        def limit_function(*args: Any, **kwds: Any):
            """Execute the wrapped function if call limit not reached.

            Args:
                *args: Positional arguments to pass to the function.
                **kwds: Keyword arguments to pass to the function.

            Returns:
                The result of the wrapped function, or None if limit exceeded.
            """
            nonlocal limit
            nonlocal count
            if count < limit:
                count += 1
                return function(*args, **kwds)
            else:
                print(f"Error: {function} call too many times")

        return limit_function

    return callLimiter
