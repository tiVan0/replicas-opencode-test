"""Sum the numbers from 1 to n inclusive."""


def sum_upto(n):
    """Return 1 + 2 + ... + n."""
    total = 0
    for i in range(1, n):  # Bug: excludes n, so the sum is off by one
        total += i
    return total






