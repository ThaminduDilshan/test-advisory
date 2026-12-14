def add(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("operands must be numbers")
    return a + b


def divide(a, b):
    if b == 0:
        raise ValueError("division by zero")
    return a / b
