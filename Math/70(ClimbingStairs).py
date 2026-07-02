#Leetcode 70
#Climbing Stairs
#Easy

def climbStairs(n):
    if n <= 2:
        return n

    prev2, prev1 = 1, 2

    for _ in range(3, n + 1):
        curr = prev1 + prev2
        prev2 = prev1
        prev1 = curr

    return prev1


n = int(input())
print(climbStairs(n))

#Time Complexity: O(n)
#Space Complexity: O(1)