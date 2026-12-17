#!/usr/bin/env python3

import sys
import re

parameter = len(sys.argv) - 1
if parameter == 2:
    keyword = sys.argv[1]
    string = sys.argv[2]
    appears = re.findall(keyword, string)
    if len(appears) == 0:
        print("none")
    else:
        print(len(appears))
else:
    print("none")
