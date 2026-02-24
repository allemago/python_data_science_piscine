#!/usr/bin/env python3.10

import argparse
import sys


def display_sums(input_str: str) -> None:
    """
    Print a breakdown of character types found in the given string.

    Args:
        input_str: The text to analyze for character statistics.
    """
    upper_case_count = sum(1 for c in input_str if c.isupper())
    lower_case_count = sum(1 for c in input_str if c.islower())
    punctuation_set = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    punctuation_count = sum(c in punctuation_set for c in input_str)
    spaces_count = sum(1 for c in input_str if c.isspace())
    digits_count = sum(1 for c in input_str if c.isdigit())

    print(f"The text contains {len(input_str)} characters:")
    print(f"{upper_case_count} upper letters")
    print(f"{lower_case_count} lower letters")
    print(f"{punctuation_count} punctuation marks")
    print(f"{spaces_count} spaces")
    print(f"{digits_count} digits")


def get_input() -> str:
    """
    Prompt the user for text input until a non-empty string is provided.

    Returns:
        The user input with a trailing newline appended.
    """
    while True:
        input_str = input("What is the text to count?\n")
        if input_str:
            break

    return input_str + '\n'


def handle_args(parser: argparse.ArgumentParser) -> argparse.Namespace:
    """
    Parse command-line arguments or prompt for interactive input.

    Args:
        parser: The argument parser to configure and use.

    Returns:
        Namespace containing input_str from CLI or user prompt.
    """
    parser.add_argument("input_str", nargs="?", metavar="STRING", type=str)

    assert len(sys.argv) <= 2, "more than one argument is provided"

    args = parser.parse_args()

    if not args.input_str:
        args.input_str = get_input()

    return args


def main() -> None:
    """
    Entry point: parse arguments and display character statistics.
    """
    try:
        parser = argparse.ArgumentParser()
        args = handle_args(parser)
        display_sums(args.input_str)
    except (EOFError, KeyboardInterrupt):
        sys.exit(0)
    except AssertionError as e:
        print(f"AssertionError: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
