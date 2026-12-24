n=int(input())
for i in range(1,n+1):
    a,b,c=map(int,input().split())
    med=a+b+c-max(a,b,c)-min(a,b,c)
    print(f"Case {i}: {med}")
