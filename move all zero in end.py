a=[1,0,0,4,5,0]
tot=[]
zero=[]
for i in a:
    if i !=0:
        tot.append(i)
    else:
        zero.append(i)
meg=tot+zero
print(tot)