def minimum(a, b, c):
    result = a
    if b < result:
        result = b
    if c < result:
        result = c
    return result
