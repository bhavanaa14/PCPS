# Recursive method
def power(a, n):
    if n == 0:
        return 1
    return a * power(a, n - 1)

# Iterative method
def power_iter(a, n):
    result = 1
    for i in range(n):
        result = result * a
    return result

a = int(input("Enter base: "))
n = int(input("Enter power: "))

print("Using recursion:", power(a, n))
print("Using iteration:", power_iter(a, n))