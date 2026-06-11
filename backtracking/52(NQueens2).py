# LeetCode 52
# N-Queens II
# Hard

class Solution:
    def totalNQueens(self, n: int) -> int:
        count = 0

        def backtrack(path):
            nonlocal count

            if len(path) == n:
                count += 1
                return

            row = len(path)

            for col in range(n):
                valid = True

                for prevRow in range(len(path)):
                    prevCol = path[prevRow]

                    if prevCol == col or abs(prevRow - row) == abs(prevCol - col):
                        valid = False
                        break

                if valid:
                    path.append(col)
                    backtrack(path)
                    path.pop()

        backtrack([])
        return count
    
# Time Complexity: O(n!)
# Space Complexity: O(n)