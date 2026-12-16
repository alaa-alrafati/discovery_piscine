#! /usr/bin/env python3

print("Enter the first number: ")
num1 = int(input())

print("Enter the second number: ")
num2 = int(input())

mult = num1 * num2
if mult > 0:
    print(num1, "x", num2, "=", mult)
    print("The result is positive.")
elif mult < 0:
    print(num1, "x", num2, "=", mult)
    print("The result is negative.")
else:
    print(num1, "x", num2, "=", mult)
    print("The result is positive and negative.")

