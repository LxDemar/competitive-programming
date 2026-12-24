n,k = map(int, input().split())
a = (n+1)// 2
if k <= a:
    print(2*k - 1)
else:
    print(2*(k - a))