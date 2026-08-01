#Leetcode 2597
#Beautiful Subsets
#Medium


from ast import List


class Solution:
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        nums.sort()
        count=0

        def backtrack(start,path):
            nonlocal count
            for i in range(start,len(nums)):
                if nums[i]+k not in path and nums[i]-k not in path:
                    path.append(nums[i])
                    backtrack(i+1, path)
                    count+=1
                    path.pop()
        backtrack(0,[])
        return count            









#Time Complexity: O(2^n), where n is the length of the input list nums. In the worst case, we may explore all possible subsets of nums, leading to exponential time complexity.
#Space Complexity: O(n), where n is the length of the input list nums. The space complexity is determined by the maximum depth of the recursion stack, which can go up to n in the worst case.