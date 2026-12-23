#!/usr/bin/env python3
import sys

if len(sys.argv) != 2:
    print("none")
else:
    str = sys.argv[1]
    result = ""
    z_char = []
    for char in str:
        if char == "z":
            z_char.append("z")
        result = "".join(z_char)
    if result == "":
        print("none")
    else:
        print(result)
