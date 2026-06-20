#Leetcode 84
#Largest Rectangle in Histogram
#hard

from typing import List


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        stack = []  # pair: (index, height)

        for i, h in enumerate(heights):
            start = i

            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                maxArea = max(maxArea, height * (i - index))
                start = index

            stack.append((start, h))

        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights) - i))

        return maxArea
    
# Time Complexity: O(n) where n is the number of bars in the histogram. We iterate through each bar once.
# Space Complexity: O(n) in the worst case, where n is the number of bars in the histogram. The stack can hold all bars in the worst case.