#Leetcode 28
# Find the index of the first occurrence of needle in haystack, or -1 if needle is not part of haystack.
# Easy


def strStr(haystack, needle):
    n = len(haystack)
    m = len(needle)

    for i in range(n - m + 1):
        if haystack[i:i + m] == needle:
            return i

    return -1


# Example
print(strStr("sadbutsad", "sad"))
print(strStr("leetcode", "leeto"))

#Time Complexity: O((N-M) * M), where N is the length of haystack and M is the length of needle. In the worst case, we may have to check every substring of haystack of length M.
#Space Complexity: O(1), as we are using a constant amount of extra space.