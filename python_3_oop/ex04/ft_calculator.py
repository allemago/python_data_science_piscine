#!/usr/bin/env python3

class calculator:
    """Calculator for vector operations."""

    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        """
        Calculate and print the dot product of two vectors.

        Args:
            V1: The first vector.
            V2: The second vector.
        """
        dot_product = 0
        for i in range(len(V1)):
            dot_product += V1[i] * V2[i]

        print(f"Dot product is: {dot_product}")

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        """
        Add two vectors element-wise and print the result.

        Args:
            V1: The first vector.
            V2: The second vector.
        """
        add_lst = [float(x + y) for x, y in zip(V1, V2)]
        print(f"Add vector is: {add_lst}")

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        """
        Subtract two vectors element-wise and print the result.

        Args:
            V1: The first vector.
            V2: The second vector.
        """
        sous_lst = [float(x - y) for x, y in zip(V1, V2)]
        print(f"Sous vector is: {sous_lst}")
