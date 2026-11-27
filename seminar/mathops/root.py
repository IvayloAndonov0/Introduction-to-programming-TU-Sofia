def root(x, n=2):
    if n == 0:
        raise ValueError("Root degree cannot be 0.")
    if x < 0:
        if n % 2 == 0:
            raise ValueError("Even root of a negative number is not real.")
        return -((-x) ** (1 / n))
    return x ** (1 / n)
