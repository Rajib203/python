#sum of n natural numbers
def NNS(n):
    if n<=1:
        return n
    else:
        return n+NNS(n-1)
n=int(input("enetr a  number: "))
if n<=0:
    print("enetr a positive number")

else:
    print("the sum of natural number is:",NNS(n))
