#one linedfiboancci
fibo=lambda x:x if x<=1 else fibo(x-1)+fibo(x-2)
print([fibo(i) for i in range(10)])