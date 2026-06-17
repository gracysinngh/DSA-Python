#Leetcode 875
#Koko Eating Bananas
#medium

from typing import List
import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        low,high=1,max(piles)

        while low<high:
            mid=(low+high)//2

            hours=0

            for pile in piles:
                hours+=math.ceil(pile/mid)

            if hours<=h:
                high=mid
            else:
                low=mid+1
        return low
        
# Time Complexity: O(n*log(m)) where n is the number of piles and m is the maximum number of bananas in a pile. The binary search runs in log(m) time and for each mid value, we iterate through all piles to calculate the hours.
# Space Complexity: O(1) since we are using a constant amount of extra space.