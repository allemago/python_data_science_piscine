#!/usr/bin/env python3.10

import sys

from ft_filter import ft_filter


def is_valid_str(s: str) -> bool:
    """
    Check if a string contains only alphanumeric characters and spaces.

    Args:
        s: The string to validate.

    Returns:
        True if valid, False otherwise.
    """
    if not s.replace(" ", "").isalnum():
        return False
    return True


def check_args() -> None:
    """
    Assert that exactly two arguments are provided and the first is valid.

    Raises:
        AssertionError: If argument count or format is incorrect.
    """
    assert len(sys.argv) == 3
    assert is_valid_str(sys.argv[1])


def main() -> None:
    """
    Entry point: filter words from argv[1] longer than argv[2] and print them.
    """
    try:
        check_args()
        s = sys.argv[1]
        n = int(sys.argv[2])
        words = s.split()
        result = [w for w in ft_filter(lambda x: len(x) > n, words)]
        print(result)
    except (AssertionError, ValueError):
        print("AssertionError: the arguments are bad")
        sys.exit(1)
    except TypeError as e:
        print(f"TypeError: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
