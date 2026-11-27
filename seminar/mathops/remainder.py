def remainder(a, b):
    if b == 0:
        raise ZeroDivisionError("Division by zero.")
    return a % b
