def calculator():
    print("Simple Calculator")
    print("Operations: +, -, *, /")
    num1 = int(input("Enter first number: "))
    op = input("Enter operation: ")
    num2 = int(input("Enter second number: "))

    if op == '+':
        result = num1 + num2
    elif op == '-':
        result = num1 - num2
    elif op == '*':
        result = num1 * num2
    elif op == '/':
        if num2 == 0:
            print("Error: Division by zero.")
            return
        result = num1 / num2
    else:
        print("Invalid operation.")
        return

        print("Result:", result)
        
    if __name__ == "__main__":
        calculator()