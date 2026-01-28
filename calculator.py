num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

while True:
    operation = input("Enter operation (+, -, *, or /): ")

    if operation == '+':
        result = num1 + num2
        print("The result is:", result)
        break
    
    elif operation == '-':
        result = num1 - num2
        print("The result is:", result)
        break
    
    elif operation == '*':
        result = num1 * num2
        print("The result is:", result)
        break

    elif operation == '/':
        if num2 != 0:
            result = num1 / num2
            print("The result is:", result)
            break
        else:
            print("Error: Division by zero is not allowed.")
            break

    else:
        print("Invalid operation. Please enter + or -.")