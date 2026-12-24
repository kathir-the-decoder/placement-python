n=int(input("Enter the size of matrix: "))
a=[]
for i in range(n):
    a.append(list(map(int, input().split())))

for i in range(n):
    for j in range(n):
        if a[i][j] !=a[j][i]:
            flag=False
            break
if flag:
    print("symmetric")
else:
    print("not ")