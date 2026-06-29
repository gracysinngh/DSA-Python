#Leetcode 1863
#Sum of All Subset XOR Totals
#Easy

def subsetXORSum(nums):
    total = 0
    path = []

    def backtrack(index):
        nonlocal total

        if index == len(nums):
            xor = 0
            for num in path:
                xor ^= num
            total += xor
            return

        path.append(nums[index])
        backtrack(index + 1)
        path.pop()

        backtrack(index + 1)

    backtrack(0)
    return total


print(subsetXORSum([1, 3]))   # 6

#Time complexity: O(2^n), where n is the length of the input array nums. This is because we are generating all possible subsets of the array, and there are 2^n subsets in total.
#Space complexity: O(n), where n is the length of the input array nums. This is because we are using a path list to store the current subset, which can have at most n elements. Additionally, the recursion stack can go up to n levels deep in the worst case.