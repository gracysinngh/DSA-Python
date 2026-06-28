#Leetcode 258
#Add Digits
#Easy

def addDigits(num):
    while num >= 10:
        total = 0
        while num > 0:
            total += num % 10
            num //= 10
        num = total
    return num


print(addDigits(38))   # 2
print(addDigits(0))    # 0
print(addDigits(999))  # 9

#Time Complexity: O(log n)
#Space Complexity: O(1)