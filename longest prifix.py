n=input("Enter the string: ").split()
res=""
for i in range(len(min(n,key=len))):
    ch=n[0][i]
    flag=True   

    for j in n:
        if j[i] != ch:
            flag=False
            break
    if flag:
         res +=ch
    else:
        break
print(res)



    