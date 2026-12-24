n=str(input())
a=0
b=0
for i in range(len(n)):
    if n[i].isupper():
        a+=1
    else:
        b+=1

if a==b:
    print(n.lower())
elif a>b:
    print(n.upper())
else:
    print(n.lower())