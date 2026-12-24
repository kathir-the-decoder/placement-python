n= int(input("Enter the matrix size: "))
a=[]
b=[]
print("First matric is: ")
for i in range(n):
    a.append(list(map(int, input().split())))
print("Second matrix: ")
for i in range(n):
    b.append(list(map(int, input().split())))
res=[]
for i in range(n):
      res.append([0]*n)
for i in range(n):
    for j in range(n):
        for k in range(n):
            res[i][j] +=a[i][k]*b[k][j]
print("The multiplied matrix is: ")
for i in res:
    print(*i)