# import roman
# s = input().upper()
# print(roman.fromRoman(s))
a = input().upper()
n = {'I':1, 'V':5, 'X':10, 'L':50, 'C':100, 'D':500, 'M':1000}
res = 0
for i in range(len(a)):
    if i < len(a)-1 and n[a[i]] < n[a[i+1]]:
        res -= n[a[i]]
    else:
        res += n[a[i]]

print(res)
