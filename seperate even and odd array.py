n=int(input("Enter the number: "))
n=list(map(int, input().split()))
odd=[]
eve=[]
for i in n:
    if i %2==0:
        eve.append(i)
    else:
        odd.append(i)
print(odd)
print(eve)