import art
def add(n1, n2):
    return n1 + n2
def sub(n1,n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide (n1, n2):
    return n1 // n2

dictionary = {"+": add, "-": sub, "*": multiply, "//": divide}

# print(dictionary["*"](4,2))
def calculator():
    print(art.logo)
    should_accumulate = True
    num1 = float(input("what is the first num? :"))
    while should_accumulate:
        for symbol in dictionary:
            print(symbol)
        operation_symbol = input("pick an operation:")
        num2 = float(input("what is the second number? :"))
        answer = dictionary[operation_symbol](num1,  num2)
        print(f"{num1} {operation_symbol} {num2} = {answer} ")
        choice = input (f"Type 'Yes' to continue {answer}, or type 'New' to start a new calculation: ").lower()

        if choice == "yes":
            num1 = answer
        else:
            should_accumulate = False
            print("\n"*20)
            calculator ()

calculator()