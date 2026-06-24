#Leetcode 125
#Valid Palindrome
#easy


def isPalindrome(s):
    left = 0
    right = len(s) - 1

    while left < right:
        while left < right and not s[left].isalnum():
            left += 1

        while left < right and not s[right].isalnum():
            right -= 1

        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True


s = "A man, a plan, a canal: Panama"
print(isPalindrome(s))

# Time Complexity: O(n) where n is the length of the input string. We traverse the string once using two pointers.
# Space Complexity: O(1) since we are using only a constant amount of extra space for the pointers and comparisons.
