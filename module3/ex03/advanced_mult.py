#!/usr/bin/env python3

num = 0
while num <= 10:
    print("Table of ", num, ": ", end=" ")
    y = 0
    while y <= 10:
        if y < 10:
            print(num * y, end=" ")
        else:
            print (num * y)
        y += 1
    num += 1
