while True:
    print("1 for add, 2 to sub, 3 to multiply, 4 for division, 5 to exit")

    choice=int(input("enter ur choice"))
    a=int(input("enter 1st number "))
    b=int(input("enter 1st number "))
    


    match(choice):
        case 1: print("Result is ",(a+b))
        case 2: print("Result is ",(a-b))
        case 3: print("Result is ",(a*b))
        case 4: print("Result is ",(a/b))
        case 5:
            print("exit")
            break
        case _: print("invalid")