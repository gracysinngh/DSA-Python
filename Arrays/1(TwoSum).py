# LeetCode 1
# Two Sum
# Easy

from ast import List
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
              if i!=j and  nums[i]+nums[j]==target:
                return[i,j]
        return[]
    
# Time Complexity: O(n^2)
# Space Complexity: O(1)
