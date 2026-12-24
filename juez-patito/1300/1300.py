while True:
    try:
        x=int(input())
        a=list(map(int,input().split()))
        ul=a[-1]
        print(a.count(ul))
    except (EOFError,ValueError):
        break