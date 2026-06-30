#Leetcode 1323
#Maximum 69 Number
#Easy

class Solution:
    def maximum69Number(self, num: int) -> int:
        return int(str(num).replace("6", "9", 1))
    
# Test the solution
sol = Solution()
print(sol.maximum69Number(9669))  # 9969

#Time Complexity: O(d), where d is the number of digits in the input number. We convert the number to a string and perform a single replacement operation.
#Space Complexity: O(d), as we are creating a string representation of the number, which takes up space proportional to the number of digits.