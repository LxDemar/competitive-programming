a,b=map(int, input().split())
c=list(map(int, input().split()))
for i in c:
    b-=i
n=b//5
s=b-((a-1)*10)
if b<0 or s<0:
    print(-1)
else:
    print(n)