"""
FAMOUS DYNAMIC PROGRAMMING PROBLEMS
----------------------------------
Included Problems:
1. Fibonacci Number
2. Number Factor Problem
3. House Robber
4. Convert String (Edit Distance)
5. 0/1 Knapsack
6. Longest Common Subsequence (LCS)
7. Minimum Cost to Reach Last Cell
8. Number of Ways to Reach Last Cell
"""

# ==================================================
# 1️⃣ FIBONACCI NUMBER
# ==================================================
def fibonacci(n):
    # dp[i] = ith Fibonacci number
    dp = [0] * (n + 1)
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


# Example
print("Fibonacci:", fibonacci(7))  # Output: 13


# ==================================================
# 2️⃣ NUMBER FACTOR PROBLEM
# Ways to express n using {1, 3, 4}
# ==================================================
def number_factor(n):
    dp = [0] * (n + 1)

    dp[0] = dp[1] = dp[2] = 1
    dp[3] = 2

    for i in range(4, n + 1):
        dp[i] = dp[i - 1] + dp[i - 3] + dp[i - 4]

    return dp[n]


# Example
print("Number Factor:", number_factor(5))  # Output: 6


# ==================================================
# 3️⃣ HOUSE ROBBER
# Cannot rob adjacent houses
# ==================================================
def house_robber(houses):
    if not houses:
        return 0

    dp = [0] * len(houses)
    dp[0] = houses[0]

    if len(houses) > 1:
        dp[1] = max(houses[0], houses[1])

    for i in range(2, len(houses)):
        dp[i] = max(houses[i] + dp[i - 2], dp[i - 1])

    return dp[-1]


# Example
print("House Robber:", house_robber([6, 7, 1, 30, 8, 2, 4]))  # Output: 41


# ==================================================
# 4️⃣ CONVERT STRING (EDIT DISTANCE)
# Insert, Delete, Replace
# ==================================================
def edit_distance(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Base cases
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    # Fill table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],    # delete
                    dp[i][j - 1],    # insert
                    dp[i - 1][j - 1] # replace
                )

    return dp[m][n]


# Example
print("Edit Distance:", edit_distance("horse", "ros"))  # Output: 3


# ==================================================
# 5️⃣ 0/1 KNAPSACK
# ==================================================
def knapsack_01(weights, values, capacity):
    n = len(values)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    values[i - 1] + dp[i - 1][w - weights[i - 1]],
                    dp[i - 1][w]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity]


# Example
weights = [1, 3, 4, 5]
values = [1, 4, 5, 7]
capacity = 7
print("0/1 Knapsack:", knapsack_01(weights, values, capacity))  # Output: 9


# ==================================================
# 6️⃣ LONGEST COMMON SUBSEQUENCE (LCS)
# ==================================================
def lcs(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n]


# Example
print("LCS:", lcs("AGGTAB", "GXTXAYB"))  # Output: 4


# ==================================================
# 7️⃣ MINIMUM COST TO REACH LAST CELL
# Can move right or down
# ==================================================
def min_cost_path(cost):
    rows, cols = len(cost), len(cost[0])
    dp = [[0] * cols for _ in range(rows)]

    dp[0][0] = cost[0][0]

    for i in range(1, rows):
        dp[i][0] = dp[i - 1][0] + cost[i][0]

    for j in range(1, cols):
        dp[0][j] = dp[0][j - 1] + cost[0][j]

    for i in range(1, rows):
        for j in range(1, cols):
            dp[i][j] = cost[i][j] + min(dp[i - 1][j], dp[i][j - 1])

    return dp[-1][-1]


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
def number_of_paths(rows, cols):
    dp = [[0] * cols for _ in range(rows)]

    for i in range(rows):
        dp[i][0] = 1
    for j in range(cols):
        dp[0][j] = 1

    for i in range(1, rows):
        for j in range(1, cols):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

    return dp[-1][-1]


# Example
print("Number of Paths:", number_of_paths(3, 3))  # Output: 6
