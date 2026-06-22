#Leetcode 16
#3Sum Closest
#medium

class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()

        closest = nums[0] + nums[1] + nums[2]

        for i in range(len(nums)):
            left = i + 1
            right = len(nums) - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if abs(target - total) < abs(target - closest):
                    closest = total

                if total < target:
                    left += 1
                elif total > target:
                    right -= 1
                else:
                    return total

        return closest


# VS Code Test
nums = list(map(int, input("Enter array elements: ").split()))
target = int(input("Enter target: "))

obj = Solution()
print("Closest Sum:", obj.threeSumClosest(nums, target))

# Time Complexity: O(n^2) where n is the length of the input array. We sort the array and then use two pointers to find the closest sum.
# Space Complexity: O(1) since we are using only a constant amount of extra space to store the closest sum.