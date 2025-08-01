# Simple Calculator Program

# Get input from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("Choose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

operation = input("Enter the operation (1/2/3/4 or +, -, *, /): ")

# Perform the operation based on user input
if operation == '1' or operation == '+':
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
elif operation == '2' or operation == '-':
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
elif operation == '3' or operation == '*':
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
elif operation == '4' or operation == '/':
    if num2 != 0:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("Error: Division by zero is not allowed!")
else:
    print("Invalid operation! Please choose a valid operation.")