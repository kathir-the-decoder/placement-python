n=list(map(int, input().split()))
tot =0
for i in range(1,len(n)-1):
    lft=max(n[:i+1])
    ryt=max(n[i:])
    tot +=min(lft,ryt) -n[i]
print(tot)