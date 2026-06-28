#Leetcode 263
#Ugly Number
#Easy

def isUgly(n):
    if n <= 0:
        return False

    for factor in [2, 3, 5]:
        while n % factor == 0:
            n //= factor

    return n == 1


print(isUgly(6))    # True
print(isUgly(8))    # True
print(isUgly(14))   # False
print(isUgly(1))    # True
print(isUgly(0))    # False

#Time Complexity: O(log n)
#Space Complexity: O(1)