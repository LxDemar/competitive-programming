while True:
    try:
        a=int(input()) 
        b=list(map(int,input().split()))
        b=list(set(b))
        b.sort()
        if len(b)>=3:
            print(b[2])
        else:
            print(-1)
    except (EOFError,ValueError):
        break