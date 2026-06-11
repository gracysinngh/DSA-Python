# LeetCode 39
# Combination Sum
# Medium

from typing import List
class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        result=[]

        def backtrack(start,path,total):
            if target==total:
                result.append(path[:])
                return
            if total>target:
                return
            
            for i in range(start,len(candidates)):
                path.append(candidates[i])
                backtrack(i, path, total+candidates[i])
                path.pop()
        backtrack(0,[],0)
        return result
    
# Time Complexity: O(2^n)
# Space Complexity: O(n)

        