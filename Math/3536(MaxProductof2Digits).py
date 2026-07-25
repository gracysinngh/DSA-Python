#Leetcode 3536
#Maximum Product of Two Digits in an Integer
#Easy

class Solution:
    def maxProduct(self, n: int) -> int:
        maxx=0
        digits=list(map(int,str(n)))


        for i in range(len(digits)):
            for j in range(i+1, len(digits)):
                maxx=max(maxx, (digits[i] * digits[j]))

        return maxx
        

#Time Complexity: O(n^2) where n is the number of digits in the input number. This is because we are using two nested loops to iterate through all pairs of digits.
#Space Complexity: O(n) where n is the number of digits in the input number. This is because we are storing the digits of the input number in a list.