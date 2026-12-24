a=list(map(int, input().split()))
profit=0
for i in range(1,len(a)):
    if a[i] > a[i-1]:
        profit +=a[i] -a[i-1]

print(profit)
