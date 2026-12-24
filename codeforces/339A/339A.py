x=str(input())
a=[]
for i in range(0,len(x),2):
    a.append(x[i])
a.sort()
print("+".join(a))