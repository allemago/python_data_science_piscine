#!/usr/bin/env python3.10

def all_thing_is_obj(object: any) -> int:
    value = type(object)

    if value is list:
        print(f"List : {value}")
    elif value is tuple:
        print(f"Tuple : {value}")
    elif value is set:
        print(f"Set : {value}")
    elif value is dict:
        print(f"Dict : {value}")
    elif value is str:
        if object == "Brian":
            print(f"Brian is in the kitchen : {value}")
        elif object == "Toto":
            print(f"Toto is in the kitchen : {value}")
    else:
        print("Type not found")

    return 42
