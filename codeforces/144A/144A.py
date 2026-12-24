b=int(input())-1
a=list(map(int, input().split()))
m=a.index(max(a))
n = len(a) - 1 - a[::-1].index(min(a))
s=0
if n>m:
    s+=b-n+m
else:
    s+=b-n+m-1
print(s)