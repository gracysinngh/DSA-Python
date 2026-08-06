#Leetcode 3435
#Smallest visible Digit Product 1
#Easy

class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        while True:
            product = 1
            x = n

            while x > 0:
                product *= x % 10
                x //= 10

            if product % t == 0:
                return n

            n += 1

#Time Complexity: O(n * d), where n is the number of integers we check and d is the number of digits in each integer.
#Space Complexity: O(1), as we are using a constant amount of space regardless of the input size.   