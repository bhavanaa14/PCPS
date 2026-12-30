n = int(input("Enter a number: "))
temp = n
sum = 0
power = len(str(n))

while n > 0:
    r = n % 10
    sum = sum + r ** power
    n = n // 10

if temp == sum:
    print("Armstrong number")
else:
    print("Not an Armstrong number")