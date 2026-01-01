num1 = float(input("Enter the first number:"))
num2 = float(input("Enter the second number:"))

operator = input("Enter the operator(+, _, *, /)")

if operator == "+" :
    print("The addition of the given number is :", num1 + num2)

elif operator == "-" :
    print("The difference of the given number is:", num1 - num2)

elif operator == "*" :
    print("The multiplication of the two number is:", num1 * num2)

elif operator == "/" :
    print("The division of the given number is:", num1 / num2)
