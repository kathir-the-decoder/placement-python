n=int(input("Enter the number:"))
n=list(map(int, input().split()))
l=0
for i in n:
    if i-1 not in n:
        c =1
        while i+c in n:
            c +=1
            longest=max(l,c)
print(longest)
        