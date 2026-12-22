a = list(map(int, input().split()))
i=int(input("Enter the rotations: "))
a = a[i:] + a[:i]

print(a)