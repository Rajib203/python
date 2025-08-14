num=int(input('enter the number: '))
fact=1
for i in range(1,num+1):
    fact=fact*i
print("thr factorial number is",fact)


def NNS(n):
    if n<=1:
        return n
    else:
        return n+NNS(n-1)
n=int(input("enter the number: "))
if n<=0:
    print('enter a positive number')
else:
    print(NNS(n))