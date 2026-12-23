n=int(input("Enter the rows:"))
a=[]
grid=True
for i in range(n):
    a.append(list(map(int, input().split())))

target=sum(a[0])
for i in range(n):
    if sum(a[i] )!= target:
        grid=False
        break

for j in range(n):
    col_sum=0
    for i in range(n):
        col_sum +=a[i][j]
        i+=1
    if(col_sum !=target):
        grid=False
        break

dig1=0
dig2=0
for i in range(n):
    

    dig1 +=a[i][i]
    dig2 +=a[i][n-i-1]

if dig1 != target:
    grid=False
     
if dig2 != target:
    grid=False
    
if grid:
    print("It is magic")
else:
    print("It is not a magic")