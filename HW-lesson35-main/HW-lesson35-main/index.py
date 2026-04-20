def calculator(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            return "Division by zero not allowed"
        return a / b
    else:
        return "Invalid operator"

# Example
print(calculator(10, 5, '+'))