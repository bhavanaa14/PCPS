def simple_interest(p,t,r):
    return (p*t*r)/100
p=int(input("enter a principle amount:"))
t=int(input("enter a time :"))
r=int(input("enter a rate of interest:"))
print("SIMPLE INTEREST:",simple_interest(p,t,r))