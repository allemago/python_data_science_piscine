#!/usr/bin/env python3.10

import sys


class MorseCode:
    """Mapping of alphanumeric characters and space to Morse code symbols."""

    char_to_morse = {'A': '.-', 'B': '-...',
                     'C': '-.-.', 'D': '-..', 'E': '.',
                     'F': '..-.', 'G': '--.', 'H': '....',
                     'I': '..', 'J': '.---', 'K': '-.-',
                     'L': '.-..', 'M': '--', 'N': '-.',
                     'O': '---', 'P': '.--.', 'Q': '--.-',
                     'R': '.-.', 'S': '...', 'T': '-',
                     'U': '..-', 'V': '...-', 'W': '.--',
                     'X': '-..-', 'Y': '-.--', 'Z': '--..',
                     '1': '.----', '2': '..---', '3': '...--',
                     '4': '....-', '5': '.....', '6': '-....',
                     '7': '--...', '8': '---..', '9': '----.',
                     '0': '-----', ' ': '/'}


def convert_to_morse(input_message: str) -> str:
    """
    Translate an alphanumeric message into Morse code.

    Args:
        input_message: The text to convert (letters, digits, spaces).

    Returns:
        Morse code string with spaces between symbols and '/' for words.
    """
    morse_code = ""

    for char in input_message.upper():
        morse_code += MorseCode.char_to_morse[char]
        if char != ' ':
            morse_code += ' '

    return morse_code.rstrip()


def is_valid_str(s: str) -> bool:
    """
    Check if a string contains only alphanumeric characters and spaces.

    Args:
        s: The string to validate.

    Returns:
        True if valid and non-empty, False otherwise.
    """
    if not s:
        return False
    if not s.replace(" ", ""):
        return True
    return s.replace(" ", "").isalnum()


def main() -> None:
    """
    Entry point: convert argv[1] to Morse code and print the result.
    """
    try:
        assert len(sys.argv) == 2
        assert is_valid_str(sys.argv[1])
        input_message = sys.argv[1]
        morse_code = convert_to_morse(input_message)
        print(morse_code)
    except AssertionError:
        print("AssertionError: the arguments are bad")


if __name__ == "__main__":
    main()
