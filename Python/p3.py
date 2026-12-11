a=int(input("enetr 1st number"))
b=int(input("enetr 2nd number"))
op=input("enter a operator")

match(op):
    case "+": print("Result is ",(a+b))
    case "-":print("Result is ",(a-b))
    case "*": print("Result is ",(a*b))
    case "/":print("Result is ",(a/b))
    case _:print("invalid")


