#Leetcode 1979
#Find GCD of Array
#Easy

from typing import List

class Solution:
    def findGCD(self, nums: List[int]) -> int:
        a = min(nums)
        b = max(nums)

        while b:
            a, b = b, a % b

        return a


#Time Complexity: O(log(min(a, b))) where a and b are the minimum and maximum elements in the array.
#Space Complexity: O(1) since we are using a constant amount of space.