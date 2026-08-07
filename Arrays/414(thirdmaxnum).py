#Leetcode 414
#Third Maximum Number
#Easy


from typing import List


class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        nums.sort(reverse=True)

        count = 1
        prev = nums[0]

        for i in range(1, len(nums)):
            if nums[i] != prev:
                count += 1
                prev = nums[i]

                if count == 3:
                    return nums[i]

        return nums[0]

#Time Complexity: O(nlogn) where n is the length of the input list nums. This is because we are sorting the list, which takes O(nlogn) time.
#Space Complexity: O(1) since we are using a constant amount of extra space regardless of the input size.