def to_celsius(f):
    return (f - 32) * 5 / 9


def to_kelvin(f):
    return to_celsius(f) + 273.15
