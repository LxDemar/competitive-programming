x,y=map(int, input().split())
a=[]
for _ in range(y):
    b=list(map(int, input().split()))
    a.append(b)
a.sort(key=lambda x: x[0])
i=0
while a[i][0]<x:
    x+=a[i][1]
    i+=1
    if i==y:
        break
if i == y:
    print("YES")
else:
    print("NO")