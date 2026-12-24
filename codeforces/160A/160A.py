x=int(input())
v=list(map(int, input().split()))
v=sorted(v)
v.reverse()
s=0
p=0
c=0
for i in range(x):
    s+=v[i]
    
for i in range(x):
    if p>s:
        break
    s=s-v[i]
    p=p+v[i]
    c+=1
    
print(c)