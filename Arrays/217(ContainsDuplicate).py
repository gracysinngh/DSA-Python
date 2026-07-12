#Leetcode 217
#Contains Duplicate
#Easy

def contains_duplicate(nums):
    return len(nums) != len(set(nums))


nums = list(map(int, input("Enter numbers: ").split()))
print(contains_duplicate(nums))


#Time Complexity: O(n), where n is the number of elements in the input list. This is because converting the list to a set takes linear time.
#Space Complexity: O(n), where n is the number of unique elements in the input list. This is because we are storing the unique elements in a set.