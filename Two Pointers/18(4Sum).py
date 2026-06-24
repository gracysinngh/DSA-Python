#Leetcode 18
#4Sum
#medium

def fourSum(nums, target):
    nums.sort()
    result = []

    for i in range(len(nums)):
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        for j in range(i + 1, len(nums)):
            if j > i + 1 and nums[j] == nums[j - 1]:
                continue

            left = j + 1
            right = len(nums) - 1

            while left < right:
                total = nums[i] + nums[j] + nums[left] + nums[right]

                if total == target:
                    result.append(
                        [nums[i], nums[j], nums[left], nums[right]]
                    )

                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

                elif total < target:
                    left += 1

                else:
                    right -= 1

    return result


# Example
nums = [1, 0, -1, 0, -2, 2]
target = 0

print(fourSum(nums, target))

# Time Complexity: O(n^3) where n is the length of the input array. We have three nested loops and a two-pointer approach.
# Space Complexity: O(1) since we are using only a constant amount of extra space to store the result. However, the output list can take up space depending on the number of quadruplets found.