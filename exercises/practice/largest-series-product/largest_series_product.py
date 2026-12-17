import math

def largest_product(series, size):
    if size < 0:
        raise ValueError("span must not be negative")

    if size > len(series):
        raise ValueError("span must not exceed string length")

    if series and not series.isdigit():
        raise ValueError("digits input must only contain digits")

    return max(
        math.prod(int(digit) for digit in series[i:i+size])
        for i in range(len(series) - size + 1)
    )
