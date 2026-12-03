def is_power_of_four(n):
    return n>0 and (n & (n-1))==0 and (n % 3==1)

def is_power_of_eight(n):
    return n>0 and (n & (n-1))==0 and (n % 7==1)

num = int(input("Enter a number: "))

if is_power_of_four(num):
    print(f"{num} is a power of four.(Binary: {bin(num)})")
else:
    print(f"{num} is not a power of four.(Binary: {bin(num)})")

if is_power_of_eight(num):
    print(f"{num} is also a power of eight.")
else:
    print(f"{num} is not a power of eight.")