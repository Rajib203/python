x=[[10,45,45],
   [23,44,67],
   [45,67,89]]
y=[[56,78,88],
   [887,89,98],
   [56,78,67]]

result=[[0,0,0],
        [0,0,0],
        [0,0,0]]
for i in range(len(x)):
    for j in range(len(x[0])):
        result[i][j]=x[i][j]+y[i][j]
for r in result:
    print(r)


