n = input("Enter the string: ")

while True:
    print("1. Uppercase")
    print("2. Length")
    print("3. Lowercase")
    print("4. Palindrome")
    print("5. Reverse")
    print("6. Exit")

    ch = int(input("Enter the choice: "))

    match ch:
        case 1:
            print(n.upper())
        case 2:
            print(len(n))
        case 3:
            print(n.lower())
        case 4:
            if n == n[::-1]:
                print("Yes")
            else:
                print("No")
        case 5:
            print(n[::-1])
        case 6:
            break
        case _:
            print("Enter correct choice")