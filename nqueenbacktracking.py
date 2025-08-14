from typing import List

class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        board = [["."] * n for _ in range(n)]

        def backtrack(r):
            print(f"\nEntering backtrack(r={r})")

            # If we've placed queens in all rows (0 through n-1), we've found a valid solution
            if r == n:
                solution = ["".join(row) for row in board]
                print("Found a valid configuration:\n")
                for row_data in board:
                    print(" ".join(row_data))
                print("----------------------------")
                res.append(solution)
                return

            # Try placing a queen in each column of row r
            for c in range(n):
                print(f"  Attempting to place Queen at row={r}, col={c}")

                if self.isSafe(r, c, board):
                    board[r][c] = "Q"  # Place a queen
                    print(f"  --> Placed Queen at row={r}, col={c}. Current board:")
                    for row_data in board:
                        print(" ".join(row_data))

                    # Recurse to the next row
                    backtrack(r + 1)

                    # Backtrack: remove the queen and try another column
                    board[r][c] = "."
                    print(f"  <-- Removed Queen from row={r}, col={c} (Backtracking). Board now:")
                    for row_data in board:
                        print(" ".join(row_data))
                else:
                    print(f"  !! Position row={r}, col={c} is NOT safe, skipping.")

        backtrack(0)
        return res

    def isSafe(self, r: int, c: int, board):
        # 1) Check column above
        row = r - 1
        while row >= 0:
            if board[row][c] == "Q":
                return False
            row -= 1

        # 2) Check left-up diagonal
        row, col = r - 1, c - 1
        while row >= 0 and col >= 0:
            if board[row][col] == "Q":
                return False
            row -= 1
            col -= 1

        # 3) Check right-up diagonal
        row, col = r - 1, c + 1
        while row >= 0 and col < len(board):
            if board[row][col] == "Q":
                return False
            row -= 1
            col += 1

        return True


# -----------------------------
#           MAIN
# -----------------------------
if __name__ == "__main__":
    n = 4  # You can change this to test for different N
    solution = Solution()
    solutions = solution.solveNQueens(n)

    print("\n\nAll valid solutions:")
    for idx, sol in enumerate(solutions):
        print(f"Solution {idx+1}:")
        for row in sol:
            print(row)
        print()
    print(f"Total number of solutions for N={n}: {len(solutions)}") 