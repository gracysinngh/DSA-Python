#Leetcode 118
#Pascal's Triangle
#easy


def generate(numRows):
    result = []

    for i in range(numRows):
        row = [1] * (i + 1)

        for j in range(1, i):
            row[j] = result[i - 1][j - 1] + result[i - 1][j]

        result.append(row)

    return result


numRows = 5
print(generate(numRows))

# Time Complexity: O(numRows^2) where numRows is the number of rows in the triangle. We generate each row based on the previous row.
# Space Complexity: O(numRows^2) since we are storing the entire triangle in a list of lists.
