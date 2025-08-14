string="hello world"
dictionary={}
for i in string:
    if i in dictionary:
        continue
    elif i==" ":
        continue
    else:
        dictionary[i]=string.count(i)
print(dictionary)





