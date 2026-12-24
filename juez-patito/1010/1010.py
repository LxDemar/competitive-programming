n = int(input())
while n > 0:
    n -= 1
    s = input()
    pala = "UMSAICPC"
    r = True
    for i in pala:
        if s.count(i) < pala.count(i):
            r = False
            break
    if r:
        print("ES POSIBLE")
    else:
        print("NO ES POSIBLE")