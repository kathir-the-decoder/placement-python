num=int(input())
for i in range(1,num+1):
    for k in range(num - i):
        print(" ",end=" ")

    for j in range(1,i+1):
        print("*",end=" ")
    print()