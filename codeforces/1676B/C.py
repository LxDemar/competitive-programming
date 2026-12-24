n=int(input())
for _ in range(n):
    a=int(input())
    b=list(map(int,input().split()))
    m=min(b)
    s=0
    for i in b:
        if i!=m:
            s+=(i-m)
    print(s)