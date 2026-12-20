st1=input("Enter the string1:")
st2=input("Enter the string2:")
st1=list(sorted(st1))
st2=list(sorted(st2))
if st1==st2:
    print("anagram")
else:
    print("not")
