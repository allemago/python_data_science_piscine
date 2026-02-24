#!/usr/bin/env python3

import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """Generate a random 15-character lowercase ID.

    Returns:
        A string of 15 random lowercase letters.
    """
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """A student dataclass with auto-generated login and ID.

    Attributes:
        name: The student's first name.
        surname: The student's surname.
        active: Whether the student is active (default True).
        login: Auto-generated from first letter of name + surname.
        id: Auto-generated 15-character random ID.
    """

    name: str = field(init=True)
    surname: str = field(init=True)
    active: bool = field(init=True, default=True)
    login: str = field(init=False)
    id: str = field(init=False, default_factory=generate_id)

    def __post_init__(self):
        """Initialize computed fields after dataclass creation.

        Sets the login field from the first letter of name and surname.
        """
        self.name = self.name.replace(" ", "")
        if not self.name:
            raise ValueError("name cannot be empty.")

        self.surname = self.surname.replace(" ", "")
        if not self.surname:
            raise ValueError("surname cannot be empty.")

        self.login = "".join([self.name[0], self.surname])
