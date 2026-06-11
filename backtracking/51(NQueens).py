# LeetCode 51
# N-Queens
# Hard

from typing import List
class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        result=[]

        def backtrack(path):
            if len(path)==n:
                board=[]
                for i in range(n):
                    x=path[i]
                    p=["."]*n
                    p[x]="Q"
                    board.append("".join(p))
                result.append(board)
                return 
            
            row=len(path)
            for col in range(n):
                valid=True

                for prevRow in range(len(path)):
                    prevCol=path[prevRow]
                    if prevCol==col or abs(prevRow-row)==abs(prevCol-col):
                        valid=False
                if valid:
                    path.append(col)
                    backtrack(path)
                    path.pop()
        backtrack([])
        return result
    
# Time Complexity: O(n!)
# Space Complexity: O(n)