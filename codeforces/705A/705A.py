n=int(input())
for i in range(1,n+1,1):
    if i%2==0:
        print("I love", end=" ")
    else:
        print("I hate",end=" ")
    if i != n:
        print ("that",end=" ")
print("it")