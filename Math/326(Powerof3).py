#Leetcode 326
#Power of Three
#Easy

def isPowerOfThree(n):
    if n <= 0:
        return False

    while n % 3 == 0:
        n //= 3

    return n == 1


print(isPowerOfThree(27))   # True
print(isPowerOfThree(9))    # True
print(isPowerOfThree(45))   # False
print(isPowerOfThree(1))    # True
print(isPowerOfThree(0))    # False

#Time Complexity: O(log n)
#Space Complexity: O(1)