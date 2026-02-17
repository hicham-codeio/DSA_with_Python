"""
FAMOUS DP PROBLEMS
RECURSION + MEMOIZATION (TOP-DOWN)
---------------------------------
Problems Covered:
1. Fibonacci
2. Number Factor
3. House Robber
4. Convert String (Edit Distance)
5. 0/1 Knapsack
6. Longest Common Subsequence (LCS)
7. Minimum Cost to Reach Last Cell
8. Number of Ways to Reach Last Cell
"""

# ==================================================
# 1️⃣ FIBONACCI (Recursion + Memoization)
# ==================================================
def fibonacci(n, memo={}):
    if n <= 1:
        return n

    if n not in memo:
        memo[n] = fibonacci(n - 1, memo) + fibonacci(n - 2, memo)

    return memo[n]


# Example
print("Fibonacci:", fibonacci(7))  # Output: 13


# ==================================================
# 2️⃣ NUMBER FACTOR PROBLEM
# Ways to express n using {1,3,4}
# ==================================================
def number_factor(n, memo={}):
    if n in (0, 1, 2):
        return 1
    if n == 3:
        return 2

    if n not in memo:
        memo[n] = (
            number_factor(n - 1, memo) +
            number_factor(n - 3, memo) +
            number_factor(n - 4, memo)
        )

    return memo[n]


# Example
print("Number Factor:", number_factor(5))  # Output: 6


# ==================================================
# 3️⃣ HOUSE ROBBER
# ==================================================
def house_robber(houses, index=0, memo={}):
    if index >= len(houses):
        return 0

    if index not in memo:
        rob = houses[index] + house_robber(houses, index + 2, memo)
        skip = house_robber(houses, index + 1, memo)
        memo[index] = max(rob, skip)

    return memo[index]


# Example
houses = [6, 7, 1, 30, 8, 2, 4]
print("House Robber:", house_robber(houses))  # Output: 41


# ==================================================
# 4️⃣ CONVERT STRING (EDIT DISTANCE)
# ==================================================
def edit_distance(s1, s2, i=0, j=0, memo={}):
    if i == len(s1):
        return len(s2) - j
    if j == len(s2):
        return len(s1) - i

    key = (i, j)
    if key not in memo:
        if s1[i] == s2[j]:
            memo[key] = edit_distance(s1, s2, i + 1, j + 1, memo)
        else:
            insert = 1 + edit_distance(s1, s2, i, j + 1, memo)
            delete = 1 + edit_distance(s1, s2, i + 1, j, memo)
            replace = 1 + edit_distance(s1, s2, i + 1, j + 1, memo)
            memo[key] = min(insert, delete, replace)

    return memo[key]


# Example
print("Edit Distance:", edit_distance("horse", "ros"))  # Output: 3


# ==================================================
# 5️⃣ 0/1 KNAPSACK
# ==================================================
def knapsack_01(weights, values, capacity, index=0, memo={}):
    if index == len(values) or capacity == 0:
        return 0

    key = (index, capacity)
    if key not in memo:
        if weights[index] <= capacity:
            take = values[index] + knapsack_01(
                weights, values, capacity - weights[index], index + 1, memo
            )
            skip = knapsack_01(weights, values, capacity, index + 1, memo)
            memo[key] = max(take, skip)
        else:
            memo[key] = knapsack_01(weights, values, capacity, index + 1, memo)

    return memo[key]


# Example
weights = [1, 3, 4, 5]
values = [1, 4, 5, 7]
capacity = 7
print("0/1 Knapsack:", knapsack_01(weights, values, capacity))  # Output: 9


# ==================================================
# 6️⃣ LONGEST COMMON SUBSEQUENCE (LCS)
# ==================================================
def lcs(s1, s2, i=0, j=0, memo={}):
    if i == len(s1) or j == len(s2):
        return 0

    key = (i, j)
    if key not in memo:
        if s1[i] == s2[j]:
            memo[key] = 1 + lcs(s1, s2, i + 1, j + 1, memo)
        else:
            memo[key] = max(
                lcs(s1, s2, i + 1, j, memo),
                lcs(s1, s2, i, j + 1, memo)
            )

    return memo[key]


# Example
print("LCS:", lcs("AGGTAB", "GXTXAYB"))  # Output: 4


# ==================================================
# 7️⃣ MINIMUM COST TO REACH LAST CELL
# Can move right or down
# ==================================================
def min_cost_path(cost, i=0, j=0, memo={}):
    rows, cols = len(cost), len(cost[0])

    if i == rows - 1 and j == cols - 1:
        return cost[i][j]

    if i >= rows or j >= cols:
        return float('inf')

    key = (i, j)
    if key not in memo:
        memo[key] = cost[i][j] + min(
            min_cost_path(cost, i + 1, j, memo),
            min_cost_path(cost, i, j + 1, memo)
        )

    return memo[key]


# Example
cost = [
    [1, 3, 5],
    [2, 1, 2],
    [4, 3, 1]
]
print("Min Cost Path:", min_cost_path(cost))  # Output: 7


# ==================================================
# 8️⃣ NUMBER OF WAYS TO REACH LAST CELL
# Can move right or down
# ==================================================
def number_of_paths(i, j, rows, cols, memo={}):
    if i == rows - 1 or j == cols - 1:
        return 1

    key = (i, j)
    if key not in memo:
        memo[key] = (
            number_of_paths(i + 1, j, rows, cols, memo) +
            number_of_paths(i, j + 1, rows, cols, memo)
        )

    return memo[key]


# Example
print("Number of Paths:", number_of_paths(0, 0, 3, 3))  # Output: 6
