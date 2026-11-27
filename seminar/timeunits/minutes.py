FACTOR = 60  # seconds in one unit


def to_seconds(value):
    return value * FACTOR


def from_seconds(value):
    return value / FACTOR
