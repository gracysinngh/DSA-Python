#Leetcode 1089
#Duplicate Zeros
#Easy


from typing import List


class Solution:
    def duplicateZeros(self, arr: List[int]) -> None:
        i = 0

        while i < len(arr):
            if arr[i] == 0:
                arr.insert(i, 0)
                arr.pop()
                i += 1   # skip the duplicated zero
            i += 1

#Time Complexity: O(n) where n is the length of the input array. We iterate through the array once, and in the worst case, we may need to insert a zero and pop an element for each zero found.
#Space Complexity: O(1) since we are modifying the input array in place and not using any additional data structures that scale with the input size.