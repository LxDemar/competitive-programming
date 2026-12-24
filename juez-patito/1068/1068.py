n=int(input())
for i in range(n):
    m=int(input())
    cont=0
    for j in range(m):
        a=str(input())
        if a=="porque":
            print(cont)
        cont+=1
    