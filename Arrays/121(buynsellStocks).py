#Leetcode 136
#Single Number
#Easy

def singleNumber(nums):
    ans = 0

    for num in nums:
        ans ^= num

    return ans


nums = list(map(int, input().split()))
print(singleNumber(nums))

#Time Complexity: O(n), where n is the number of elements in the input list nums. We iterate through the list once, performing a constant-time XOR operation for each element.
#Space Complexity: O(1), as we use a constant amount of extra space for the variable ans, regardless of the size of the input list.