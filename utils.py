"""
Utility functions for BLIFT Table Generator
"""


def min_perfect_squares(n):
    """
    Find the minimum number of perfect squares that sum to n.

    Uses dynamic programming to solve the problem.
    For example: n=12 -> 12=4+4+4, so returns 3

    Args:
        n: A positive integer

    Returns:
        The minimum number of perfect squares that sum to n
    """
    dp = [float('inf')] * (n + 1)
    dp[0] = 0

    for i in range(1, n + 1):
        for s in range(1, int(i**0.5) + 1):
            dp[i] = min(dp[i], dp[i - s*s] + 1)

    return dp[n]
