# LeetCode 90
# Subsets II
# Medium

from ast import List
class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result=[]
        nums.sort()

        def backtrack(start,path):
            result.append(path[:])

            for i in range(start,len(nums)):
                if i>start and nums[i]==nums[i-1]:
                    continue
                path.append(nums[i])
                backtrack(i+1, path)
                path.pop()
        backtrack(0,[])
        return result
    
# Time Complexity: O(2^n)
# Space Complexity: O(n)
        