n=int(input())
a,b=str(n),str(n)
a=int(a[:-1])
b=int(b[:-2]+b[-1:])
if n>0:
    print(n)
elif a<=b:
    print(b)
else:
    print(a)