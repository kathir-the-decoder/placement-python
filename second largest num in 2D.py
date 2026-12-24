n=int(input("Enter the matrix size: "))
a=[]
b=[]
for i in range(n):
    a.extend(map(int, input().split()))
b=sorted(set(a))
print(a[-2])