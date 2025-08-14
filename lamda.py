double=lambda x:x*2
avg=lambda x,y,z:(x+y+z)/2
print(double(5))
print(avg(5,6,7))

l=[1,2,3,4,5]
cube=map(lambda x:x*x*x,l)
print(list(cube))

l=[1,2,3,4,5]
evens=filter(lambda x:x%2==0,l)
print(list(evens))
