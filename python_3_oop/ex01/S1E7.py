#!/usr/bin/env python3

from S1E9 import Character


class Baratheon(Character):
    """Representing the Baratheon family."""

    def __init__(
            self,
            first_name: str,
            is_alive: bool = True,
    ) -> None:
        """
        Initialize a Baratheon family member.

        Args:
            first_name: The character's first name.
            is_alive: Whether the character is alive. Defaults to True.
        """
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"

    def die(self) -> None:
        """Set the character's is_alive attribute to False."""
        self.is_alive = False

    def __str__(self) -> str:
        """
        Return a string representation of the character.

        Returns:
            A formatted string with family_name, eyes, and hairs.
        """
        return f"Vector: ('{self.family_name}', '{self.eyes}', '{self.hairs}')"

    def __repr__(self) -> str:
        """
        Return the official string representation of the character.

        Returns:
            The same output as __str__.
        """
        return self.__str__()


class Lannister(Character):
    """Representing the Lannister family."""

    def __init__(
            self,
            first_name: str,
            is_alive: bool = True,
    ) -> None:
        """
        Initialize a Lannister family member.

        Args:
            first_name: The character's first name.
            is_alive: Whether the character is alive. Defaults to True.
        """
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def die(self) -> None:
        """Set the character's is_alive attribute to False."""
        self.is_alive = False

    def __str__(self) -> str:
        """
        Return a string representation of the character.

        Returns:
            A formatted string with family_name, eyes, and hairs.
        """
        return f"Vector: ('{self.family_name}', '{self.eyes}', '{self.hairs}')"

    def __repr__(self) -> str:
        """
        Return the official string representation of the character.

        Returns:
            The same output as __str__.
        """
        return self.__str__()

    @classmethod
    def create_lannister(
        cls,
        first_name: str,
        is_alive: bool = True,
    ) -> Character:
        """
        Create a new Lannister family member.

        Args:
            first_name: The character's first name.
            is_alive: Whether the character is alive. Defaults to True.

        Returns:
            A new Lannister instance.
        """
        return cls(first_name, is_alive)
