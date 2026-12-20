ch=input("Enter the char: ")
freq={}
for i in ch:
    if i in freq:
        freq[i] +=1
    else:
        freq[i] =1
for i in freq:
  print(i,"-",freq[i])
