#!/usr/bin/env python3

import sys

parameter = len(sys.argv) - 1
x = parameter
if x < 2:
    print("none")
else:
    while(x > 0):
        print(sys.argv[x])
        x -= 1
