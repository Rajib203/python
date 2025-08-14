l=["hello",20,40,20,50,60]
d=[]
for ele in l:
    if l.count (ele)>1 and ele not in d:
        d.append(ele)
print(d)
