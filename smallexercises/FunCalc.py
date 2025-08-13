def calculator(num1, num2):
    operation = input("Choose an operation (+, -, *, /): ")
    if operation == "+":
       print(num1 + num2)
    elif operation == "-":
       print(num1 - num2)
    elif operation == "*":
       print(num1 * num2)
    elif operation == "/":
       print(num1 / num2)
    else:
      return("Invalid operation")


num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

calculator(num1, num2)
 