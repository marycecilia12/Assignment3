"""
Write a Python program that:
1.   Defines a function named factorial that takes a number as an argument and calculates
     its factorial using a loop or recursion.
2.   Returns the calculated factorial.
3.   Calls the function with a sample number and prints the output.

"""

def factorial(num):
    if num==0:
        return 1
    else:
        return num*factorial(num-1)

n=int(input("Enter a number: "))

while n<0:
    print("Factorial cannot be found for a negative number ")
    n=int(input("Please enter a valid positive number: "))

print(f"Factorial of {n} is {factorial(n)}")