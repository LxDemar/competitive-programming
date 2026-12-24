a=int(input())
while a>0:
    a-=1
    n=str(input())
    if len(n)%2==0:
        print("*")
    else:
        print(n[len(n)//2])