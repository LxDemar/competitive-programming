n = input()
a = []
for i in range(len(n)):
    a.append(n[i])
a = list(set(a))
if len(a)%2:
    print("IGNORE HIM!")
else:
    print("CHAT WITH HER!")