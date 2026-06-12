# Leetcode 17
# Letter Combinations of a Phone Number
# Medium


from typing import List
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        result=[]

        phone={
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }

        def backtrack(start,path):
            if start==len(digits):
                result.append(path)
                return
            letters=phone[digits[start]]
            for ch in letters:
                backtrack(start+1, path+ch)
        backtrack(0,"")
        return result

# Time Complexity: O(4^n)
# Space Complexity: O(n)