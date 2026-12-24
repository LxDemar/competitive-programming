for _ in range(int(input())):
    x = input()
    a = input()
    di = {ch: i for i, ch in enumerate(x)}
    pos = di[a[0]]
    su = 0
    for ch in a:
        idx = di[ch]
        su += abs(pos - idx)
        pos = idx
    print(su)