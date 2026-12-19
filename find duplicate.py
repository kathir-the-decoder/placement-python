n=int(input("Enter the number :"))
n=list(map(int, input().split()))
dup=[x for x in set(n) if n.count(x)>1]
print(dup)

