a=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18]
b=[]
c=[]
for i in a:
    if i%2==0:
        b.append(i)
    else:
        c.append(i)
print("Even number list: ",b)
print("Odd number list: ",c)