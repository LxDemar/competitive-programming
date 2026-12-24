x,y=map(int, input().split())
if x<y:
    print(-1)
elif x==y:
    print(x)
else:
    m=x//2
    p=m+x%2
    r=False
    for i in range(x):
        if p%y==0:
            r=True
            break
        m+=1
        p+=1
    if r:
        print(p)
    else:
        print(-1)