x1,y1,x2,y2=map(int, input().split())
d1=abs(x2-x1)
d2=abs(y2-y1)
if d1==d2 :
    print(x1,y2,x2,y1)
elif x1==x2 or y1==y2:
    if x1==x2:
        print(x1+d2,y1,x2+d2,y2)
    else:
        print(x1,y1+d1,x2,y2+d1)
else:
    print("-1")