#Leetcode 88
#Merge Sorted Array
#easy

def merge(nums1, m, nums2, n):
    i = m - 1
    j = n - 1
    k = m + n - 1

    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1

    return nums1


# Example
nums1 = [1, 2, 3, 0, 0, 0]
m = 3
nums2 = [2, 5, 6]
n = 3

print(merge(nums1, m, nums2, n))

# Time Complexity: O(m + n) where m and n are the lengths of nums1 and nums2 respectively. We traverse both arrays once.
# Space Complexity: O(1) since we are modifying nums1 in place and not using any extra space for another array.
