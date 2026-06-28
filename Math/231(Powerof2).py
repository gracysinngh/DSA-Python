#Leetcode 231
#Power of Two
#Easy

def isPowerOfTwo(n):
    return n > 0 and (n & (n - 1)) == 0


# Test cases
print(isPowerOfTwo(1))    # True
print(isPowerOfTwo(16))   # True
print(isPowerOfTwo(3))    # False
print(isPowerOfTwo(0))    # False
print(isPowerOfTwo(-8))   # False

#Time Complexity: O(1)
#Space Complexity: O(1)