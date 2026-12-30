# Recursive method
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

# Iterative method
def fibonacci(n):
    a = 0
    b = 1

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

n = int(input("Enter number of terms: "))

print("Using recursion:")
for i in range(n):
    print(fib(i), end=" ")

print("\nUsing iteration:")
fibonacci(n)