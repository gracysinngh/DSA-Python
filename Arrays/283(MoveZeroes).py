#Leecode 283
#Move Zeroes
#Easy

def moveZeroes(nums):
    left = 0

    for right in range(len(nums)):
        if nums[right] != 0:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1

    return nums


nums = [0, 1, 0, 3, 12]
print(moveZeroes(nums))

#Time Complexity: O(n), where n is the length of the input array. We traverse the array once, making swaps as needed.
#Space Complexity: O(1), as we are using a constant amount of extra space regardless of the input size.