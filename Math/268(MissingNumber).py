#Leetcode 268
#Missing Number
#Easy


def missing_number(nums):
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum


nums = list(map(int, input("Enter numbers: ").split()))

print("Missing Number:", missing_number(nums))


#Time Complexity: O(n), where n is the number of elements in the input list. This is because we are iterating through the list to calculate the sum.
#Space Complexity: O(1), as we are using a constant amount of space regardless of the input size.