#Leetcode 26
#Remove Duplicates from Sorted Array
#Easy

def removeDuplicates(nums):
    if not nums:
        return 0

    i = 0

    for j in range(1, len(nums)):
        if nums[j] != nums[i]:
            i += 1
            nums[i] = nums[j]

    return i + 1


# Example
nums = [1,1,2]
k = removeDuplicates(nums)

print(k)
print(nums[:k])

#Time Complexity: O(n) where n is the length of the input array. We traverse the array once.
#Space Complexity: O(1) since we are using a constant amount of space regardless of the input size.