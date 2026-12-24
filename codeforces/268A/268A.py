n=int(input())
a=[]
for i in range(n):
    b=list(map(int, input().split()))
    a.append(b)
    
c=n*(n-1)
d=0
for i in range(n):
    for j in range(n):
        if j!=i:
            if a[i][0]==a[j][1]:
                d+=1
                
print(d)    