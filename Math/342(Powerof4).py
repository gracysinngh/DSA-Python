#Leetcode 342
#Power of Four
#Easy

def isPowerOfFour(n):
    if n <= 0:
        return False

    while n % 4 == 0:
        n //= 4

    return n == 1


print(isPowerOfFour(16))   # True
print(isPowerOfFour(64))   # True
print(isPowerOfFour(8))    # False
print(isPowerOfFour(1))    # True
print(isPowerOfFour(0))    # False

#Time Complexity: O(log n)
#Space Complexity: O(1)