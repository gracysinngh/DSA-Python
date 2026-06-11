# LeetCode 46
# Permutations
# Medium

from typing import List
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result=[]

        def backtrack(path):
            if len(path)==len(nums):
                result.append(path[:])
                return

            for i in range(len(nums)):
                if nums[i] not in path:
                    path.append(nums[i])
                    backtrack(path)
                    path.pop()
        backtrack([])
        return result
    
# Time Complexity: O(n*n!)
# Space Complexity: O(n)
        