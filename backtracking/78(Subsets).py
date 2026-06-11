# LeetCode 78
# Subsets
# Medium

from ast import List
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result=[]

        def backtrack(start,path):
            result.append(path[:])

            for i in range(start,len(nums)):
                path.append(nums[i])
                backtrack(i+1,path)
                path.pop()
        backtrack(0,[])
        return result

# Time Complexity: O(2^n)
# Space Complexity: O(n)