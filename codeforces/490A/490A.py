n=int(input())
e=list(map(int, input().split()))
a=e.count(1)
b=e.count(2)
c=e.count(3)
if a==0 or b==0 or c==0:
    print(0)
else:
    m=min(a,b,c)
    print(m)
    for i in range(m):
        a=e.index(1)
        b=e.index(2)
        c=e.index(3)
        e[a],e[b],e[c]=0,0,0
        print(a+1,b+1,c+1)