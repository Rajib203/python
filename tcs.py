T=int(input( ))

E=input()
E=E.split()
E=[int(i) for i in E]

L=input()
L=L.split()
L=[int(i) for i in L]

r=0
guest=list()
for i in range(T):
    r=r+E(i)-L(i)
    guest.append(r)
print(max(guest))