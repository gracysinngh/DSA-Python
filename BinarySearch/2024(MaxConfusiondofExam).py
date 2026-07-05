#Leetcode 2024
# Maximize the Confusion of an Exam
#Medium


def maxConsecutiveAnswers(answerKey, k):

    def longest(ch):
        left = 0
        changes = 0
        ans = 0

        for right in range(len(answerKey)):
            if answerKey[right] != ch:
                changes += 1

            while changes > k:
                if answerKey[left] != ch:
                    changes -= 1
                left += 1

            ans = max(ans, right - left + 1)

        return ans

    return max(longest('T'), longest('F'))


answerKey = input("Enter answer key: ")
k = int(input("Enter k: "))

result = maxConsecutiveAnswers(answerKey, k)

print("Maximum consecutive answers:", result)


#Time complexity: O(n)
#Space complexity: O(1)