#Leetcode 14
#Longest Common Prefix
#Easy

def longestCommonPrefix(strs):
    if not strs:
        return ""

    for i in range(len(strs[0])):
        for s in strs[1:]:
            if i == len(s) or s[i] != strs[0][i]:
                return strs[0][:i]

    return strs[0]


# Example
print(longestCommonPrefix(["flower", "flow", "flight"]))
print(longestCommonPrefix(["dog", "racecar", "car"]))

#Time Complexity: O(S) where S is the sum of all characters in all strings. In the worst case, we have to compare all characters of all strings.
#Space Complexity: O(1) since we are using a constant amount of space regardless of the input size.