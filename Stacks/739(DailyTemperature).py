#Leetcode 739
#Daily Temperatures
#medium

from typing import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        ans = [0] * n
        stack = []  # stores indices

        for i, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                index = stack.pop()
                ans[index] = i - index

            stack.append(i)

        return ans
# Time Complexity: O(n) where n is the number of temperatures. We iterate through each temperature once.
# Space Complexity: O(n) in the worst case, where n is the number of temperatures. The stack can hold all indices in the worst case.