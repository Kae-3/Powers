"""
File: 01-power-set.py
Topic: Power Set, Binary Mask as a Subset Selector
"""

print("POWER SET")
print("A set with n elements has 2^n possible subsets.")
input("Press Enter to see a fixed example...")

elements = ["A", "B", "C"]
print(f"{elements} has {2 ** len(elements)} subsets.")

mask = 5
print(f"\nBinary mask 5 is {bin(mask)}.")
print("The 1 bits select elements at positions 0 and 2.")
print(f"Mask 5 selects: {[elements[i] for i in range(len(elements)) if (mask >> i) & 1]}")

n = int(input("\nEnter the number of elements (try 4 or 5): "))
if n < 0:
    print("The number of elements cannot be negative.")
    raise SystemExit
guess = int(input(f"How many subsets will a set with {n} elements have? "))

input("Press Enter to show the answer...")

subset_count = 2 ** n
print(f"\nNumber of elements: {n}")
print(f"2^{n} = {subset_count}")
print(f"Each element has 2 choices: in or out.")
print(f"Total subsets: {subset_count}")
print(f"Your original guess was: {guess}")
