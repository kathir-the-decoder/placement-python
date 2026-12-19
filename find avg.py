n=int(input("Enter the number"))
n=list(map(int, input().split(" ")))
s=sum(n)
l=len(n)
result=s/l
print(result)