from timeunits import seconds, minutes, hours, days

UNITS = {
    "s": seconds,
    "min": minutes,
    "h": hours,
    "d": days,
}


def convert(value, from_unit, to_unit):
    return UNITS[to_unit].from_seconds(UNITS[from_unit].to_seconds(value))
