"""Sum the numbers from 1 to n inclusive."""


def sum_upto(n):
    """Return 1 + 2 + ... + n."""
    total = 0
    for i in range(1, n + 1):  # Fix: include n
        total += i
    return total






