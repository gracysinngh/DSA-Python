#Leetcode 1081
#Smallest Subsequence of Distinct Characters
#Medium

class Solution:
    def smallestSubsequence(self, s: str) -> str:
        last = {ch: i for i, ch in enumerate(s)}

        stack = []

        for i, ch in enumerate(s):

            # Don't add duplicates
            if ch in stack:
                continue

            # Remove bigger characters if they appear later
            while stack and stack[-1] > ch and last[stack[-1]] > i:
                stack.pop()

            stack.append(ch)

        return "".join(stack)


#Time Complexity: O(n) where n is the length of the input string s. We iterate through the string once, and each character is pushed and popped from the stack at most once.
#Space Complexity: O(n) where n is the length of the input string s. In the worst case, we may need to store all distinct characters in the stack.