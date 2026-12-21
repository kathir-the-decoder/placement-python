a =input("Enter first string: ")
b =input("Enter second string: ")

if len(a)==len(b) and len(set(a))==len(set(b)) == len(set(zip(a,b))):
    print("Isomarphic")
else:
    print("Not an Isomarphic")