#!/usr/bin/env python3

import sys

def shrink(string):
    print(string[0:8])

def enlarge(string):
    print(string + "Z" * (8 - len(string)))

parameter = len(sys.argv) - 1

if parameter == 0:
    print("none")
else:
    for x in sys.argv[1:]:
        if len(x) > 8:
            shrink(x)
        elif len(x) < 8:
            enlarge(x)
        else:
            print(x)
