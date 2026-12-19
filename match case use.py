a = int(input("Enter the number1: "))
b = int(input("Enter the number2: "))

c = int(input("Select one option (1 to 5): "))

match c:
    case 1:
        print(round(a, b))
    case 2:
        print(pow(a, b))
    case 3:
        print(divmod(a, b))
    case 4:
        print(max(a, b))
    case 5:
        print(sum(a, b))
    case _:
        print("Invalid")