n=input()
res=max(n,key=n.count)
print(res)
print(n.count(res))