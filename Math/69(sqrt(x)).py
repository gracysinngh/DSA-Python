#Leetcode 69
#Sqrt(x)
#Easy

class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x

        left = 1
        right = x
        ans = 0

        while left <= right:
            mid = (left + right) // 2

            if mid * mid == x:
                return mid
            elif mid * mid < x:
                ans = mid
                left = mid + 1
            else:
                right = mid - 1

        return ans

#Time Complexity: O(log n), where n is the input number x. The binary search algorithm divides the search space in half with each iteration, leading to logarithmic time complexity.
#Space Complexity: O(1), as we are using a constant amount of space for variables regardless of the input size.
