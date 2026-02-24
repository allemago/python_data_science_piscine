#!/usr/bin/env python3

class calculator:
    """Calculator class for performing operations on a sequence."""

    def __init__(self, sequence: list) -> None:
        """
        Initialize calculator with a sequence.

        Args:
            sequence: A list of numbers to perform operations on.
        """
        self._sequence = sequence

    def __add__(self, object) -> None:
        """
        Add a value to each element in the sequence and print the result.

        Args:
            object: The value to add to each element.
        """
        self._sequence = [x + object for x in self._sequence]
        print(self._sequence)

    def __mul__(self, object) -> None:
        """
        Multiply each element in the sequence by a value and print the result.

        Args:
            object: The value to multiply each element by.
        """
        self._sequence = [x * object for x in self._sequence]
        print(self._sequence)

    def __sub__(self, object) -> None:
        """
        Subtract a value from each element in the sequence and print the result.

        Args:
            object: The value to subtract from each element.
        """
        self._sequence = [x - object for x in self._sequence]
        print(self._sequence)

    def __truediv__(self, object) -> None:
        """
        Divide each element in the sequence by a value and print the result.

        Args:
            object: The value to divide each element by.
        """
        self._sequence = [x / object for x in self._sequence]
        print(self._sequence)
