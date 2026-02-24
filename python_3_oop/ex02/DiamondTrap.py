#!/usr/bin/env python3

from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """King class using diamond inheritance from Baratheon and Lannister."""

    def __init__(self, first_name: str) -> None:
        """
        Initialize a King.

        Args:
            first_name: The king's first name.
        """
        super().__init__(first_name)

    def set_eyes(self, eyes: str) -> None:
        """
        Set the eye color.

        Args:
            eyes: The new eye color.
        """
        self.eyes = eyes

    def get_eyes(self) -> str:
        """
        Get the eye color.

        Returns:
            The current eye color.
        """
        return self.eyes

    def set_hairs(self, hairs: str) -> None:
        """
        Set the hair color.

        Args:
            hairs: The new hair color.
        """
        self.hairs = hairs

    def get_hairs(self) -> str:
        """
        Get the hair color.

        Returns:
            The current hair color.
        """
        return self.hairs
