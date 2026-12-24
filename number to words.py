# n= input("Enter the num: ")
# words = ["Zero", "One", "Two", "Three", "Four",
#          "Five", "Six", "Seven", "Eight", "Nine"]
# for i in n:
#     print(words[int(i)],end=" ")
n = input("Enter the number: ")

for i in n:
    match i:
        case '0':
            print("Zero", end=" ")
        case '1':
            print("One", end=" ")
        case '2':
            print("Two", end=" ")
        case '3':
            print("Three", end=" ")
        case '4':
            print("Four", end=" ")
        case '5':
            print("Five", end=" ")
        case '6':
            print("Six", end=" ")
        case '7':
            print("Seven", end=" ")
        case '8':
            print("Eight", end=" ")
        case '9':
            print("Nine", end=" ")
        case _:
            print("Invalid", end=" ")