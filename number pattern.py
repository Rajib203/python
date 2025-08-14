n=int(input("enter the rows we needed:"))
for i in range(n):
    for j in range(i+1):
        print(j+1,end=" ")
    print()

n=int(input("enter the rows we needed:"))
for i in range(n):
    for j in range(i+1):
        print(i+1,end=" ")
    print()
    
n=int(input("enter the rows we needed:"))
for i in range(n):
    for j in range(i+1):
        print(n-i,end=" ")
    print()

n=int(input("enter the rows we needed:"))
for i in range(n):
    for j in range(n-i-1):
            print(" ",end=" ")
    for j in range(i+1):
        print(j+1,end=" ")
    print()
    
n=int(input("enter the number of rows:"))
k=ord("A")
for i in range(n):
    for j in range(i+1):
        print(chr(k),end=" ")
        k=k+1
    print()
        
