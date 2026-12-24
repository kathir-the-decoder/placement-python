a=input()
b=input()
res=""
for i in range(len(a)):
    for j in range(i+1,len(a)+1):
        sub=a[i:j]
        if sub in b and len(sub) >len(res):
            res=sub
print(res)