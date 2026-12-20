n=int(input("Enter the num"))
n=list(map(int, input().split()))
buy=n[0]
profit=0
for i in n:
    buy=min(buy,i)
    profit=max(profit,i-buy)
print(profit)