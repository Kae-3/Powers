"""
File: 02-bit-probe.py
Topic: Bit Probe - Checking the j-th Bit
"""

print("BIT PROBE")
print("The expression (n >> j) & 1 checks whether bit j is ON.")
input("Press Enter to see fixed examples...")

for number in (12, 7):
    print(f"\nNumber: {number}")
    print(f"Binary: {bin(number)}")
    print(f"Bit 2: {(number >> 2) & 1}")
    print(f"Bit 1: {(number >> 1) & 1}")

n = int(input("\nEnter a number (try 9 or 6): "))
print(f"\nBinary of {n}: {bin(n)[2:]}")
guess = int(input(f"What is bit 2 of {n}? "))

input("Press Enter to show the answer...")

bit_value = (n >> 2) & 1
print(f"\n{n} >> 2 = {n >> 2}")
print(f"({n} >> 2) & 1 = {bit_value}")
print(f"Bit 2 is: {bit_value}")
print(f"Your original guess was: {guess}")
