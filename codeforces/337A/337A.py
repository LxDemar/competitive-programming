n,m=list(map(int, input().split()))
a=list(map(int, input().split()))
a.sort()
rest=a[-1]-a[0]
for i in range(0,m-n+1,1):
    if a[i+n-1]-a[i]<=rest:
        rest=a[i+n-1]-a[i]
print(rest)