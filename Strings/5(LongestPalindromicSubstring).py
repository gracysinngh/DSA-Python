#Leetcode 5
#Longest Palindromic Substring
#medium
class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        resLen = 0

        for i in range(len(s)):
            # Odd length
            l, r = i, i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > resLen:
                    res = s[l:r + 1]
                    resLen = r - l + 1
                l -= 1
                r += 1

            # Even length
            l, r = i, i + 1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > resLen:
                    res = s[l:r + 1]
                    resLen = r - l + 1
                l -= 1
                r += 1

        return res


# Test
s = input("Enter string: ")
obj = Solution()
print(obj.longestPalindrome(s))

# Time Complexity: O(n^2) where n is the length of the input string. We expand around each character and check for palindromes.
# Space Complexity: O(1) since we are using only a constant amount of extra space to store the result and its length.