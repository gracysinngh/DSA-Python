#Leetcode 628
#maximum Product of Three Numbers
#Easy

from typing import List


class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        nums.sort()

        return max(
            nums[-1] * nums[-2] * nums[-3],  # 3 largest numbers
            nums[0] * nums[1] * nums[-1]     # 2 smallest and the largest
        )

#Time Complexity: O(nlogn) due to sorting the array.
#Space Complexity: O(1) since we are using constant space.

