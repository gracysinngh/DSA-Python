#Leetcode 344. 
# Reverse String
#Easy

def reverseString(s):
    left = 0
    right = len(s) - 1

    while left < right:
        s[left], s[right] = s[right], s[left]

        left += 1
        right -= 1


# VS Code testing
s = ["h", "e", "l", "l", "o"]

reverseString(s)

print(s)

#Timecomplexity: O(n)
#Spacecomplexity: O(1)