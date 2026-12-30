# Recursive method
def sum_digits(n):
    if n == 0:
        return 0
    return n % 10 + sum_digits(n // 10)

# Iterative method
def sum_iter(n):
    total = 0
    while n > 0:
        total = total + n % 10
        n = n // 10
    return total

n = int(input("Enter a number: "))

print("Using recursion:", sum_digits(n))
print("Using iteration:", sum_iter(n))