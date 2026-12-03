def binary_exponentiation(base, exponent):
    result = 1
    current_power = base
    
    print(f"\nCalculating {base}^{exponent} (Exponent in binary: {bin(exponent)})")
    
    while exponent > 0:
        if (exponent & 1) == 1:
            result *= current_power
            print(f"Bit is 1 -> Multiply result by {current_power} => result = {result}")
        else:
            print(f"Bit is 0 -> Skip multiplication")
            
        current_power *= current_power
        exponent >>= 1
        
    return result

base = int(input("Enter the base: "))
exp = int(input("Enter a non-negative exponent: "))

ans = binary_exponentiation(base, exp)
print(f"\nFinal Answer: {ans}")