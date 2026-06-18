#Leetcode 20
#Valid Parenthesis
#easy

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for ch in s:
            if ch == '(':
                stack.append(')')
            elif ch == '[':
                stack.append(']')
            elif ch == '{':
                stack.append('}')
            else:
                if not stack or stack.pop() != ch:
                    return False

        return not stack

# Time Complexity: O(n) where n is the length of the input string s. We iterate through each character in the string once.
# Space Complexity: O(n) in the worst case, where n is the length of the