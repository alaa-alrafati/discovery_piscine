#!/usr/bin/env python3

import sys

parameter = len(sys.argv) - 1

if parameter != 2:
    print("none")
else:
    num1 = int(sys.argv[1])
    num2 = int(sys.argv[2])
    if num1 < num2:
        numbers = list(range(num1, num2 + 1))
        print(numbers)
