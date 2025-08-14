lst1=[1,3,4,5,6]
lst2=[0,7,8,9,5]
print("the first list are: "+str(lst1))
print("the second list are: "+str(lst2))
lst1.sort()
lst2.sort()
if lst1==lst2:
    print("the list are equal")
else:
    print("the list are unidentical")