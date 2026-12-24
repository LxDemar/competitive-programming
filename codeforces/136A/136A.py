n=int(input())
v=list(map(int, input().split()))
w=[]

for i in range(n):
    for j in range(n):
        if v[j]==i+1:
            w.append(j+1)
            
print(*w)