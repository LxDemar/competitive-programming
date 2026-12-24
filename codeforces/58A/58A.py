n=str(input())
b='hello'
p=0
for c in n:
    if c == b[p]:
        p += 1
        if p == 5:
            break
if p==5:
    print('YES')
else:
    print('NO')