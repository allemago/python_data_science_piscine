#!/usr/bin/env python3

from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract base class for characters."""

    def __init__(
            self,
            first_name: str,
            is_alive: bool = True,
    ):
        """Initialize character.

        Args:
            first_name: Character's first name
            is_alive: Alive state (default True)
        """
        self.first_name = first_name
        self.is_alive = is_alive

    @abstractmethod
    def die(self):
        pass


class Stark(Character):
    """Stark character implementation."""

    def die(self):
        """Mark character as dead."""
        self.is_alive = False
