#!/usr/bin/env python3

from DiamondTrap import King

try:
    Joffrey = King("Joffrey")
    print(Joffrey.__dict__)
    Joffrey.set_eyes("blue")
    Joffrey.set_hairs("light")
    print(Joffrey.get_eyes())
    print(Joffrey.get_hairs())
    print(Joffrey.__dict__)
except (
    TypeError,
    ValueError,
    Exception
) as e:
    print(f"Error: {e}")
