#Leetcode 216
# Combination Sum III
#Medium

def combinationSum3(k, n):
    result = []

    def backtrack(start, path, total):
        if len(path) == k:
            if total == n:
                result.append(path[:])
            return

        for num in range(start, 10):
            if total + num > n:
                break

            path.append(num)
            backtrack(num + 1, path, total + num)
            path.pop()

    backtrack(1, [], 0)
    return result


k = int(input("Enter k: "))
n = int(input("Enter n: "))

print(combinationSum3(k, n))


#Time complexity: O(2^n)
#Space complexity: O(n)