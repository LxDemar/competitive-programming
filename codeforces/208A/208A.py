def Wub (i,n):
    if i+2>=len(n):
        return False
    return n[i:i+3]=="WUB"

n=str(input())
a=""
b=[]
i=0
while i<len(n):
    if Wub(i,n):
        if a:
            b.append(a)
            a=''
        i+=3  
    else:
        a+=n[i]
        i+=1
if a:
    b.append(a)

print(' '.join(b))