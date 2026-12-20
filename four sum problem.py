n=int(input("Enter the num: "))
n=list(map(int, input().split()))
target=int(input("Enter the target:"))
s=len(n)
res=set()
for i in range(s):
    for j in range(i+1,s):
        for k in range(j+1,s):
            for l in range(k+1,s):
                if n[i]+n[j]+n[k]+n[l] == target:
                    res.add(tuple(sorted([n[i],n[j],n[k],n[l]])))
for x in sorted(res):
    print(list(x))