n,m,a,b=list(map(int, input().split()))
espe=n//m
nor=n%m
costo=espe*b+nor*a
if nor*a>b:
    costo=(espe+1)*b
    
if n*a<costo:
    costo=n*a
print(costo)