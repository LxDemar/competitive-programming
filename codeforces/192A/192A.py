n=int(input())
a=[]
i=1
c=1
r=False
while i<n:
    a.append(i)
    c+=1
    i=int(c*(c+1)/2)
i=0
j=len(a)-1
while i<=j:
    m=a[i]+a[j]
    if m==n:
        r=True
        break
    elif m>n:
        j-=1
    else:
        i+=1
if r:
    print("YES")
else:
    print("NO")
