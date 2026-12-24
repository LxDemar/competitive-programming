#Football
n=str(input())
a=0
b=0
for i in range(len(n)):
    if int(n[i])==0:
        a+=1
        b=0
    else:
        b+=1
        a=0
    if a==7 or b==7:
        print("YES")
        break

if a!=7 and b!=7:
    print("NO")