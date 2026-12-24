n=str(input())
n=n.strip('{}')
n = n.split(', ')
if '' in n:
    n={}
else:
    n = set(map(str, n))
print(len(n))