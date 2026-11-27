FACTOR = 0.01  # meters in one unit


def to_meters(value):
    return value * FACTOR


def from_meters(value):
    return value / FACTOR
