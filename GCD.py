def computegcd(a,b):
    if b==0:
        return a
    else:
        return computegcd(b,a%b)
n1=int(input("Enter the number n1: "))
n2=int(input("Enter the number n2:"))
print(computegcd(n1,n2))
