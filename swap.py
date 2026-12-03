

print("XOR SWAP")
print("XOR can exchange two values without using a third variable.")
input("Press Enter to see fixed example values...")

a = 5   
b = 9
print(f"Starting values: a = {a}, b = {b}")

a ^= b
b ^= a
a ^= b

print(f"After swapping: a = {a}, b = {b}")

number = int(input("\nEnter a number (try 3 or 7): "))
guess = int(input(f"What will {number} become after swapping it with 8? "))

a = number
b = 8

a ^= b
b ^= a
a ^= b

print("The custom XOR swap is now complete.")
input("Press Enter to show the swapped value...")

print(f"Your number became: {a}")
print(f"Your original guess was: {guess}")
