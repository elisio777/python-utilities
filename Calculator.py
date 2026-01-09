#Python calculator
operator = input("Enter an operator: (/ * - +): ")
number = int(input("Enter first number: "))
number2 = int(input("Enter the second number: "))
if operator == "-":
    print(number - number2)
elif operator == "+":
    print(number + number2)
elif operator == "*":
    print(number * number2)
elif operator == "/":
    print(number / number2)