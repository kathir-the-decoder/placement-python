n=int(input("Enter the number:"))
n=list(map(int,input().split(" ")))
maximum=sorted(n)
maximum=maximum[-2]
print(maximum)