# Recursive method
def fact(n):
    if n == 0 or n == 1:
        return 1
    return n * fact(n - 1)

# Iterative method
def factorial(n):
    f = 1
    for i in range(1, n + 1):
        f = f * i
    return f

n = int(input("Enter a number: "))

print("Factorial using recursion:", fact(n))
print("Factorial using iteration:", factorial(n))