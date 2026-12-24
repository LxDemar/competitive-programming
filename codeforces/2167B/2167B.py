n=int(input())
for _ in range(n):
    m=int(input())
    a,b=map(str, input().split())
    a="".join(sorted(a))
    b="".join(sorted(b))
    if a==b:
        print("YES")
    else:
        print("NO")