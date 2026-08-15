#Leetcode 20
#Valid Parentheses
#Easy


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

#Time Complexity: O(n), where n is the length of the input string s. We traverse the string once, and each push and pop operation on the stack takes O(1) time.
#Space Complexity: O(n), in the worst case, we may need to store all opening brackets in the stack.