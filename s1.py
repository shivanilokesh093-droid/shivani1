n = input("Enter a non-negative integer: ")
if n.isdigit():
    n = int(n)
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    print(f"Factorial of {n} is {fact}")
else:
    print("Error: Please enter a valid non-negative integer.")

a=12
b=45
print(a+b)
