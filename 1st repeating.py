ch=input("Enter the string: ")
for i in ch:
    if ch.count(i) > 1:
        print(i)
        break
else:
    print(-1)