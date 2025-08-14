n=int(input("entr the number to check prime number:"))
flag=1
for i in range(2,n//2):
    if(n%i==0):
        flag=0
        break
    if(flag):
        print("the number",n,"is prime")
    else:
        print("not prime")
