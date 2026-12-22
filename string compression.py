n= input()
res=""
count=1
for i in range(1,len(n)):
    if n[i]==n[i-1]:
        count +=1
    else:
        res +=n[i-1] +str(count)
        count =1
if n:
    res +=n[-1] + str(count)
print(res)