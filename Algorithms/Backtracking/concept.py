"""
====================================================
BACKTRACKING – ALL CORE CONCEPTS (ONE FILE)
====================================================

Problems Included:
1. Generate All Binary Strings
2. Generate All Permutations
3. Generate All Subsets (Power Set)
4. N-Queens Problem
5. Rat in a Maze
6. Sudoku Solver
7. Graph Coloring
8. Combination Sum
"""

# ==================================================
# 1️⃣ GENERATE ALL BINARY STRINGS OF LENGTH N
# ==================================================
def generate_binary(n, current=""):
    if len(current) == n:
        print(current)
        return

    generate_binary(n, current + "0")
    generate_binary(n, current + "1")


# Example
print("Binary Strings:")
generate_binary(3)
print()


# ==================================================
# 2️⃣ GENERATE ALL PERMUTATIONS OF A STRING
# ==================================================
def permutations(s, path="", used=None):
    if used is None:
        used = [False] * len(s)

    if len(path) == len(s):
        print(path)
        return

    for i in range(len(s)):
        if not used[i]:
            used[i] = True
            permutations(s, path + s[i], used)
            used[i] = False  # backtrack


# Example
print("Permutations:")
permutations("ABC")
print()


# ==================================================
# 3️⃣ GENERATE ALL SUBSETS (POWER SET)
# ==================================================
def subsets(nums, index=0, current=[]):
    if index == len(nums):
        print(current)
        return

    # Include element
    subsets(nums, index + 1, current + [nums[index]])

    # Exclude element
    subsets(nums, index + 1, current)


# Example
print("Subsets:")
subsets([1, 2, 3])
print()


# ==================================================
# 4️⃣ N-QUEENS PROBLEM
# ==================================================
def solve_n_queens(n):
    board = [-1] * n
    solutions = []

    def is_safe(row, col):
        for r in range(row):
            if board[r] == col or abs(board[r] - col) == abs(r - row):
                return False
        return True

    def backtrack(row):
        if row == n:
            solutions.append(board[:])
            return

        for col in range(n):
            if is_safe(row, col):
                board[row] = col
                backtrack(row + 1)
                board[row] = -1  # backtrack

    backtrack(0)
    return solutions


# Example
print("N-Queens (n=4):")
print(solve_n_queens(4))
print()


# ==================================================
# 5️⃣ RAT IN A MAZE
# Can move Right (R) or Down (D)
# ==================================================
def rat_in_maze(maze):
    n = len(maze)
    paths = []

    def backtrack(i, j, path):
        if i == n - 1 and j == n - 1:
            paths.append(path)
            return

        if i < n and j < n and maze[i][j] == 1:
            maze[i][j] = 0  # mark visited

            backtrack(i + 1, j, path + "D")
            backtrack(i, j + 1, path + "R")

            maze[i][j] = 1  # backtrack

    backtrack(0, 0, "")
    return paths


# Example
maze = [
    [1, 0, 0],
    [1, 1, 0],
    [0, 1, 1]
]
print("Rat in a Maze Paths:")
print(rat_in_maze(maze))
print()


# ==================================================
# 6️⃣ SUDOKU SOLVER
# ==================================================
def solve_sudoku(board):
    def is_valid(row, col, num):
        for i in range(9):
            if board[row][i] == num or board[i][col] == num:
                return False

        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(3):
            for j in range(3):
                if board[start_row + i][start_col + j] == num:
                    return False
        return True

    def backtrack():
        for row in range(9):
            for col in range(9):
                if board[row][col] == 0:
                    for num in range(1, 10):
                        if is_valid(row, col, num):
                            board[row][col] = num
                            if backtrack():
                                return True
                            board[row][col] = 0  # backtrack
                    return False
        return True

    backtrack()
    return board


# Example (part
