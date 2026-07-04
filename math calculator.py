# MATHEMATICAL CALCULATOR

print("MATHEMATICAL CALCULATOR")

while True:

    print()

    num1 = float(input("Enter first number: "))

    operation = input("Enter operation (+,-,*,/,//,**,%,C,OFF): ")

    if operation == "OFF":
        print("Calculator is OFF")
        break

    elif operation == "C":
        print("Screen Cleared")
        continue

    num2 = float(input("Enter second number: "))

    if operation == "+":
        answer = num1 + num2
        print("Answer =", answer)

    elif operation == "-":
        answer = num1 - num2
        print("Answer =", answer)

    elif operation == "*":
        answer = num1 * num2
        print("Answer =", answer)

    elif operation == "/":
        if num2 == 0:
            print("Cannot divide by zero")
        else:
            answer = num1 / num2
            print("Answer =", answer)

    elif operation == "//":
        if num2 == 0:
            print("Cannot divide by zero")
        else:
            answer = num1 // num2
            print("Answer =", answer)

    elif operation == "**":
        answer = num1 ** num2
        print("Answer =", answer)

    elif operation == "%":
        if num2 == 0:
            print("Cannot divide by zero")
        else:
            answer = num1 % num2
            print("Answer =", answer)

    else:
        print("Invalid operation")