from length import millimeters, centimeters, meters, kilometers

UNITS = {
    "mm": millimeters,
    "cm": centimeters,
    "m": meters,
    "km": kilometers,
}


def convert(value, from_unit, to_unit):
    return UNITS[to_unit].from_meters(UNITS[from_unit].to_meters(value))
