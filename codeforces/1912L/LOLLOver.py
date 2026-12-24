n=int(input())
a=str(input())
pos=0
for i in range(1,n):
    ant=a[:i]
    sig=a[i:]
    if ant.count("L")!= sig.count("L") and ant.count("O")!= sig.count("O"):
        pos=i
        break
    
if pos!=0:
    print(pos)
else:
    print(-1)
