num=int(input("entr the number: "))
if num==1:
    print("1 is not prime a prime number")
if num>1:
    for n in range(2,num):
        if num%2==0:
            print("this is not an prime number")
            break
        else:
            print(num,"is a prime number")
