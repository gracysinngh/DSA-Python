# Leetcode 131
# Palindrome Partitioning
# Medium

from typing import List
class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []

        def dfs(start, path):
            if start == len(s):
                res.append(path[:])
                return

            for end in range(start, len(s)):

                # PRUNING
                if s[start:end+1] != s[start:end+1][::-1]:
                    continue

                path.append(s[start:end+1])

                dfs(end + 1, path)

                path.pop()

        dfs(0, [])
        return res
    
# Time Complexity: O(n * 2^n)
# Space Complexity: O(n)