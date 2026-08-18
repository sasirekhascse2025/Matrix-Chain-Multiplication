import time
import random


def matrix_chain_order(p):
    """
    Matrix Chain Multiplication using Dynamic Programming
    Time Complexity: O(n^3)
    Space Complexity: O(n^2)
    """
    n = len(p) - 1

    # dp[i][j] stores minimum scalar multiplications
    dp = [[0 for _ in range(n)] for _ in range(n)]

    # Store split points for optimal parenthesization
    split = [[0 for _ in range(n)] for _ in range(n)]

    # Chain length
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            dp[i][j] = float('inf')

            for k in range(i, j):
                cost = (
                    dp[i][k]
                    + dp[k + 1][j]
                    + p[i] * p[k + 1] * p[j + 1]
                )

                if cost < dp[i][j]:
                    dp[i][j] = cost
                    split[i][j] = k

    return dp[0][n - 1], split


def print_optimal_parenthesis(split, i, j):
    if i == j:
        return f"M{i + 1}"

    k = split[i][j]

    left = print_optimal_parenthesis(split, i, k)
    right = print_optimal_parenthesis(split, k + 1, j)

    return f"({left} × {right})"


def performance_analysis():
    sizes = [5, 10, 20, 30, 40]

    print(f"{'Matrices':>12} {'Time(ms)':>15} {'Optimal Cost':>18}")
    print("-" * 48)

    for n in sizes:
        # Generate random matrix dimensions
        dimensions = [random.randint(10, 100) for _ in range(n + 1)]

        start = time.perf_counter()

        for _ in range(10):
            cost, split = matrix_chain_order(dimensions)

        elapsed_time = (time.perf_counter() - start) / 10 * 1000

        print(f"{n:>12} {elapsed_time:>15.4f} {cost:>18}")


# Main
# Matrices:
# M1 = 10 x 20
# M2 = 20 x 30
# M3 = 30 x 40
# M4 = 40 x 30
dimensions = [10, 20, 30, 40, 30]

cost, split = matrix_chain_order(dimensions)

print("Matrix Dimensions:")
for i in range(len(dimensions) - 1):
    print(f"M{i + 1} = {dimensions[i]} x {dimensions[i + 1]}")

print()
print("Optimal Cost:", cost)

parenthesis = print_optimal_parenthesis(
    split, 0, len(dimensions) - 2
)

print("Optimal Parenthesization:", parenthesis)

print()
performance_analysis()