
#Q20. Write a function that takes two numbers and an operator (+, -, *, /) and returns the calculated result.


def calculator(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            return "Cannot divide by zero"
        return a / b
    else:
        return "Invalid Operator"

print("Result =", calculator(20, 10, "+"))