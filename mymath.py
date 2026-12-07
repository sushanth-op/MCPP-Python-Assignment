# Q3: User-defined Python Module:
# This module contains mathematical functions that can be reused in other programs.


def factorial(n):
    """Return the factorial of a non-negative integer."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    result = 1
    for number in range(1, n + 1):
        result *= number
    return result


def is_prime(n):
    """Return True if n is a prime number, otherwise return False."""
    if n <= 1:
        return False

    for number in range(2, int(n ** 0.5) + 1):
        if n % number == 0:
            return False
    return True


def reverse_number(n):
    """Return the number formed by reversing the digits of n."""
    sign = -1 if n < 0 else 1
    reversed_value = int(str(abs(n))[::-1])
    return sign * reversed_value
