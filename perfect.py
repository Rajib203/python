num=int(input("Enter the number: "))
result=0
for i in range(1,num):
    if(num%i==0):
        result=result+i
if result==num:
    print(num,"this is a perfect number")
else:
    print("this number not perfect")