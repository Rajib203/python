n=int(input('enter the nuber to check fibo: '))
a,b=0,1
s=0
for i in range(1,n):
    print(s,end=" ")
    s=a+b
    b=a
    a=s

