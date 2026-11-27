import math


def is_valid(a, b, c):
    return a + b > c and a + c > b and b + c > a


def perimeter(a, b, c):
    return a + b + c


def area(a, b, c):
    # Heron's formula
    p = perimeter(a, b, c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))
