#!/usr/bin/env python3.10

import sys


def odd_or_even(num: int) -> None:
    if num % 2 == 0:
        print("I'm Even.")
    else:
        print("I'm Odd.")


def is_integer(arg: any) -> bool:
    try:
        int(arg)
        return True
    except ValueError:
        return False


try:
    args_len = len(sys.argv)
    assert args_len <= 2, "more than one argument is provided"
    if args_len > 1:
        assert is_integer(sys.argv[1]), "argument is not an integer"
        odd_or_even(int(sys.argv[1]))
except AssertionError as e:
    print(f"AssertionError: {e}")
