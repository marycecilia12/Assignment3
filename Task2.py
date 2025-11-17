import math

n=int(input("Enter a number: "))
while n<0:
    print("Factorial cannot be found for a negative number ")
    n = int(input("Please enter a valid positive number: "))
square_root=math.sqrt(n)
print(f"Square root: {square_root}")
log_nat=math.log(n)
print(f"Logarithm: {log_nat}")
sine=math.sin(n)
print(f"Sine: {sine}")
