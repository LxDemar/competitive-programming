x=str(input())
y=str(input())
x=x.upper()
y=y.upper()
a=True
for i in range(len(x)):
    if ord(x[i])>ord(y[i]):
        print(1)
        a=False
        break
    elif ord(x[i])<ord(y[i]):
        print(-1)
        a=False
        break
if a==True:
    print(0)