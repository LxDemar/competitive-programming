#Cadenas Bailarinas
a=int(input())
for b in range(a):
    r=True
    n=str(input())
    text=""
    for i in range(len(n)):
        if n[i]!=" ":
            if r:
                text+=n[i].upper()
                r=False
            else:
                text+=n[i].lower()
                r=True
        else:
            text+=" "
    print(text)