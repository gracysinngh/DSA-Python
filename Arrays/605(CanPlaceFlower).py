#Leetcode 605
#canPlaceFlowers
#Easy

from typing import List

class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        for i in range(len(flowerbed)):
            if (
                flowerbed[i] == 0
                and (i == 0 or flowerbed[i - 1] == 0)
                and (i == len(flowerbed) - 1 or flowerbed[i + 1] == 0)
            ):
                flowerbed[i] = 1
                n -= 1

                if n == 0:
                    return True

        return n <= 0


# Test the solution
sol = Solution()

print(sol.canPlaceFlowers([1, 0, 0, 0, 1], 1))  # True
print(sol.canPlaceFlowers([1, 0, 0, 0, 1], 2))  # False
print(sol.canPlaceFlowers([0], 1))              # True
print(sol.canPlaceFlowers([0, 0, 1, 0, 0], 2))  # True

#Time Complexity: O(n), where n is the length of the flowerbed array. We iterate through the flowerbed once.
#Space Complexity: O(1), as we are using a constant amount of extra space regardless of the input size.