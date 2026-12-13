def _is_palin(n: int) -> bool:
    if n < 0:
        return False
    s = str(n)
    return s == s[::-1]


def largest(min_factor, max_factor):
    """Given a range of numbers, find the largest palindromes which
       are products of two numbers within that range.

    :param min_factor: int with a default value of 0
    :param max_factor: int
    :return: tuple of (palindrome, iterable).
             Iterable should contain both factors of the palindrome in an arbitrary order.
    """

    if min_factor > max_factor:
        raise ValueError("min must be <= max")

    max_palin = None
    factors = []
    
    for i in range(max_factor, min_factor-1, -1):
        if max_palin is not None and i * i < max_palin:
            break

        for j in range(i, min_factor-1, -1):
            prod = i * j
            
            if max_palin is not None and prod < max_palin:
                break
            
            if _is_palin(prod):
                if max_palin is None or prod > max_palin:
                    max_palin = prod
                    factors = [[i, j]]
                elif prod == max_palin:
                    factors.append([i, j])
        
    return max_palin, factors


def smallest(min_factor, max_factor):
    """Given a range of numbers, find the smallest palindromes which
    are products of two numbers within that range.

    :param min_factor: int with a default value of 0
    :param max_factor: int
    :return: tuple of (palindrome, iterable).
    Iterable should contain both factors of the palindrome in an arbitrary order.
    """

    if min_factor > max_factor:
        raise ValueError("min must be <= max")

    min_palin = None
    factors = []
    
    for i in range(min_factor, max_factor+1):
        if min_palin is not None and i * i > min_palin:
            break

        for j in range(i, max_factor+1):
            prod = i * j
            
            if min_palin is not None and prod > min_palin:
                break
            
            if _is_palin(prod):
                if min_palin is None or prod < min_palin:
                    min_palin = prod
                    factors = [[i, j]]
                elif prod == min_palin:
                    factors.append([i, j])

    return min_palin, factors
