#Leetcode 9
#Palindrome Number
#Easy

def isPalindrome(x):
    if x < 0:
        return False

    original = x
    reverse = 0

    while x > 0:
        digit = x % 10
        reverse = reverse * 10 + digit
        x //= 10

    return original == reverse


# Example
print(isPalindrome(121))
print(isPalindrome(-121))
print(isPalindrome(10))

#Time Complexity: O(log10(n)) where n is the input number. This is because we are dividing the number by 10 in each iteration of the while loop.
#Space Complexity: O(1) since we are using a constant amount of space regardless of the input size.