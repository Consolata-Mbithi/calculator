num1 = int(input("Enter first number:"))
num2 =  int(input("Enter second number:"))
operation = input("Enter the operation(+ , * , - , / ):")


if operation == '+':
    result = num1 + num2
elif operation == '-':
    result = num1 - num2
elif operation == '*':
    result = num1 * num2
elif operation == '/':
    if num2 != 0:
        result = num1 / num2
    else:
        print("Error: Division by zero is not allowed")
        exit()
else:
    print("Error: Invalid operation")
    exit()

# Display the result
print(f"{num1} {operation} {num2} = {result}")