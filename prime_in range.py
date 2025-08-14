low=int(input("Enter the lower limit: "))
upper=int(input("Enter the upper limit: "))
for num in range(low,upper+1):
    if num>1:
        for i in range(2,num):
            if num%i==0:
                break
        else:
            print(num)


l=[]
for i in range(20,50):
    for j in range(2,i):
        if(i%j==0):
            break
    else:
        l.append(i)
print(l)