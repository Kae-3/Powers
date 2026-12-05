"""
File: 03-bit-diff.py
Topic: Bit Difference
"""

print("BIT DIFFERENCE")
print("XOR marks differing bits with 1.")
input("Press Enter to see fixed examples...")

for first, second in ((5, 3), (9, 5)):
    xor_result = first ^ second
    difference = bin(xor_result).count("1")
    print(f"\n{first} ^ {second} = {xor_result}")
    print(f"Binary XOR: {bin(xor_result)}")
    print(f"Different bits: {difference}")

n = int(input("\nEnter a number (try 4 or 6): "))
guess = int(input(f"How many bits differ between {n} and 7? "))

input("Press Enter to show the answer...")

xor_result = n ^ 7
difference = bin(xor_result).count("1")

print(f"\nXOR expression: {n} ^ 7 = {xor_result}")
print(f"Binary result: {bin(xor_result)}")
print(f"Number of different bits: {difference}")
print(f"Your original guess was: {guess}")
