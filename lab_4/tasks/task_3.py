import math

def is_prime(n):
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    limit = math.isqrt(n)
    for divisor in range(5, limit + 1, 6):
        if n % divisor == 0 or n % (divisor + 2) == 0:
            return False

    return True