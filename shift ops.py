

print("SHIFT OPERATIONS")
input("Press Enter to see the shift examples...")

print("Left shift doubles a number; right shift halves it.")
print(f"3 << 1 = {3 << 1}")
print(f"12 >> 1 = {12 >> 1}")
print(f"3 << 2 = {3 << 2}")
print(f"12 >> 2 = {12 >> 2}")

number = int(input("\nEnter a number (try 5 or 8): "))
guess = int(input(f"What is {number} << 2? "))

input("Press Enter to show the answer...")

shifted = number << 2

print(f"Original number: {number}")
print(f"{number} << 2 = {shifted}")
print(f"Left shift by 2 multiplied the number by 4.")
print(f"Your original guess was: {guess}")
