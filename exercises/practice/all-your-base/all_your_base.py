def rebase(input_base, digits, output_base):
    if input_base < 2:
        raise ValueError("input base must be >= 2")
    if output_base < 2:
        raise ValueError("output base must be >= 2")

    number = 0
    for d in digits:
        if d < 0 or d >= input_base:
            raise ValueError("all digits must satisfy 0 <= d < input base")
        number = number * input_base + d

    if number == 0:
        return [0]

    output_digits = []
    while number > 0:
        number, remainder = divmod(number, output_base)
        output_digits.append(remainder)

    output_digits.reverse()
    return output_digits
