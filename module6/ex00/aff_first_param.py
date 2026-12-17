#! /usr/bin/env python3

import sys

parameter = len(sys.argv) - 1
if (parameter == 0):
    print("none")
else:
    print(sys.argv[1])
