#Leetcode 345
#Reverse Vowels of a String
#Easy

def reverseVowels(s):
    vowels = set("aeiouAEIOU")
    s = list(s)

    left, right = 0, len(s) - 1

    while left < right:
        while left < right and s[left] not in vowels:
            left += 1

        while left < right and s[right] not in vowels:
            right -= 1

        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1

    return "".join(s)


print(reverseVowels("IceCreAm"))

#Time Complexity: O(n), where n is the length of the input string. We traverse the string once, making swaps as needed.
#Space Complexity: O(n), where n is the length of the input string. We create a list to store the characters of the string, which takes up additional space.