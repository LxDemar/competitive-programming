n=int(input())
a=list(map(int, input().split()))
a=a[1::]
b=list(map(int, input().split()))
b=b[1::]
for i in range(1,n+1,1):
    if i in a:
        r=True
    elif i in b:
        r=True
    else:
        r=False 
        break
    
if r:
    print("I become the guy.")
else:
    print("Oh, my keyboard!")