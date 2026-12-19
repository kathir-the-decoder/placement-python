from array import array
a=int(input())
a=array("i",map(int,input().split()))
b=int(input())
b=array("i",map(int,input().split()))
a=list(a)
b=list(b)
tot=sorted(a+b)
print(tot)