#!/usr/bin/env python3.10

def NULL_not_found(object: any) -> int:
    value = type(object)

    if value is float and object != object:
        print(f"Cheese: {object} {value}")
    elif value is int and object == 0:
        print(f"Zero: {object} {value}")
    elif value is str and object == "":
        print(f"Empty: {object} {value}")
    elif value is bool and object is False:
        print(f"Fake: {object} {value}")
    elif object is None:
        print(f"Nothing: {object} {value}")
    else:
        print("Type not found")
        return 1

    return 0
