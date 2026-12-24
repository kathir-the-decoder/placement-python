n=int(input("Enter the size of matrix: "))
a=[]
for i in range(n):
    a.append(list(map(int, input().split())))

for i in range(n):
    print("Row",i+1,"-",sum(a[i]))