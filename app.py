from math import isfinite, isinf


def add(a, b):
    """Return the sum, raising OverflowError if finite ints or floats sum to infinity."""
    result = a + b
    if isinstance(result, float) and isinf(result) and all(
        isinstance(value, int) or (isinstance(value, float) and isfinite(value))
        for value in (a, b)
    ):
        raise OverflowError("addition result exceeds the floating-point range")
    return result


def subtract(a, b):
    return a - b


if __name__ == "__main__":
    print(add(2, 3))
