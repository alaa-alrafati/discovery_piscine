#!/usr/bin/env python3

original_list = [2, 8, 9, 48, 8, 22, -12, 2]
modified_list = []

for x in original_list:
    if x > 5:
        modified_list.append(x + 2)
print(original_list)
print(set(modified_list))
