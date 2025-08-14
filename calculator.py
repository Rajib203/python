def add(a,b):
    return a+b
def diff(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
a=int(input("enter the value of a:"))
b=int(input("enter the value of b:"))
print("1.addition")
print("2.subtraction")
choice=int(input("enter your choice"))
if choice==1:
    c=add(a,b)
    print("result:",c)
elif choice==2:
    c=diff(a,b)
    print("result;",c)