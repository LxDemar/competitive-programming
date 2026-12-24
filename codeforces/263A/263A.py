def hallar_posicion():
    for i in range(5):
        for j in range(5):
            if a[i][j]==1:
                return i,j
                
a=[]
for i in range(5):
    v=list(map(int, input().split()))
    a.append(v)

m,n=hallar_posicion()
c=0
if m>2:
    c+=m-2
elif m<2:
    c+=2-m
    
if n>2:
    c+=n-2
elif n<2:
    c+=2-n
    
print(c)