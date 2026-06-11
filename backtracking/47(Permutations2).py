# LeetCode 47
# Permutations II
# Medium

from ast import List
class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        used=[False]*len(nums)
        result=[]

        def backtrack(path):
            if len(path)==len(nums):
                result.append(path[:])
                return
            
            for i in range(len(nums)):
                if used[i]:
                    continue
                if i>0 and nums[i]==nums[i-1] and not used[i-1]:
                    continue
                used[i]=True
                path.append(nums[i])
                backtrack(path)
                path.pop()
                used[i]=False

        backtrack([])
        return result
    
# Time Complexity: O(n*n!)
# Space Complexity: O(n)


        