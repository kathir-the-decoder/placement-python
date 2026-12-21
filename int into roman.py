n = int(input("Enter the number: "))

values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
roman = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
res=""
for i in range(len(values)):
    while n >=values[i]:
        res +=roman[i]
        n -= values[i]

print(res)