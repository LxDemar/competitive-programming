a=list(map(int, input().split()))
con=0
while a[0]!=1 and a[1]!=1:
    a[0]-=1
    a[1]-=1
    con+=1
    
if con%2!=0:
    print("Malvika")
else:
    print("Akshat")