a=list(map(int, input().split()))
profit=0
buy=a[0]
for i in a[1:]:
    buy=min(a[i],i)
    profit=max(profit,i-buy)
print(profit)
# for i in range(1,len(a)):
#     if a[i] > a[i-1]:
#         profit +=a[i] -a[i-1]

# print(profit)
