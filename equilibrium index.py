n = int(input())
a = list(map(int, input().split()))
for i in range(n):
    lft=sum( a[:i])
    rit=sum(a[i+1:])
    if lft==rit:
        print(i)
        break
else:
    print(-1)