#!/usr/bin/env python3

from S1E9 import Character, Stark

try:
    Ned = Stark("Ned")
    print(Ned.__dict__)
    print(Ned.is_alive)
    Ned.die()
    print(Ned.is_alive)
    print(Ned.__doc__)
    print(Ned.__init__.__doc__)
    print(Ned.die.__doc__)
    print("---")
    Lyanna = Stark("Lyanna", False)
    print(Lyanna.__dict__)
    hodor = Character("hodor")  # should make an error (from subject)
except (
    TypeError,
    ValueError,
    Exception
) as e:
    print(f"Error: {e}")
