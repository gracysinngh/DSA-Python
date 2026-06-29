#Leetcode 455
#Assign Cookies
#Easy

def findContentChildren(g, s):
    g.sort()
    s.sort()

    child = 0
    cookie = 0

    while child < len(g) and cookie < len(s):
        if s[cookie] >= g[child]:
            child += 1
        cookie += 1

    return child


print(findContentChildren([1, 2, 3], [1, 1]))      # 1
print(findContentChildren([1, 2], [1, 2, 3]))       # 2

#Time complexity: O(n log n + m log m), where n is the length of the input array g and m is the length of the input array s. This is because we are sorting both arrays, which takes O(n log n) and O(m log m) time respectively. The while loop runs in O(n + m) time, which is dominated by the sorting step.
#Space complexity: O(1), as we are using a constant amount of extra space for