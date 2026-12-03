"""
File: 03-sign-detect.py
Topic: XOR for Sign Detection

This program detects whether two numbers have different signs using XOR.
"""

print("XOR SIGN DETECTION")
print("If (n ^ m) is negative, the numbers generally have different signs.")
input("Press Enter to see fixed examples...")

same_sign = 4 ^ 2
different_sign = 4 ^ -2

print(f"4 ^ 2 = {same_sign}  -> same signs, positive result")
print(f"4 ^ -2 = {different_sign}  -> different signs, negative result")

number = int(input("\nEnter a number (try 5 or -3): "))
guess = input(f"Will {number} ^ -8 be positive or negative? ").strip().lower()

input("Press Enter to show the XOR result...")

xor_result = number ^ -8
actual = "negative" if xor_result < 0 else "positive"

print(f"{number} ^ -8 = {xor_result}")
print(f"The calculated XOR value is {actual}.")
print(f"Your original guess was: {guess}")
print("A negative XOR result indicates different signs.")
