#!/usr/bin/env python3

import sys

def downcase_it(string):
    return(string.lower())

parameter = len(sys.argv) - 1

if parameter == 0:
    print("none")
else:
    for x in sys.argv[1:]:
        print(downcase_it(x))
