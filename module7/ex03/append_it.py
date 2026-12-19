#!/usr/bin/env python3

import sys

parameter = len(sys.argv) - 1

if parameter == 0:
    print("none")
else:
    for string in sys.argv[1:]:
        match = string.find("ism", len(string) - 3)
        if match == -1:
            print(f"{string}ism")


        
