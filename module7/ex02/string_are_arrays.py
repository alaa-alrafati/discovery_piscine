#!/usr/bin/env python3

import sys

parameter = len(sys.argv) - 1

if parameter != 1:
    print("none")
else:
    string = ""
    for x in sys.argv[1]:
        if x == "z":
            string += "z"
    if string != "":
        print(string)
    else:
        print("none")

