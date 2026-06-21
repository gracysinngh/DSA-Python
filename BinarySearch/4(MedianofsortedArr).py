#Leetcode 4
#Median of Two Sorted Arrays
#hard

class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        nums = nums1 + nums2
        nums.sort()

        n = len(nums)

        if n % 2 == 1:
            return nums[n // 2]

        return (nums[n // 2 - 1] + nums[n // 2]) / 2


# Test
nums1 = [1, 3]
nums2 = [2]

ans = Solution().findMedianSortedArrays(nums1, nums2)
print(ans)

# Time Complexity: O((m + n) log(m + n)) where m and n are the lengths of the two input arrays. We combine and sort the arrays.
# Space Complexity: O(m + n) for the combined array that we create to hold all elements from both input arrays.