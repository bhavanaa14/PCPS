N =int(input("Enter a number:"))
if N<=0:
    print("enter a positive number")
else:    
    total=0
    for i in range(1,N+1):
       total+=i
    print("SUM OF N NUMBER'S IS:",total)