#!/usr/bin/env python3

import sys

parameter = len(sys.argv) - 1

if parameter == 0:
    print("none")
else:
    print(f"parameters: {parameter}")
    p = sys.argv[1:]
    for x in p:
        print(f"{x}: {len(x)}")


