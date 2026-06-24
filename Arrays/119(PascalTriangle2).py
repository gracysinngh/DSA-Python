#Leetcode 119
#Pascal's Triangle II
#easy

def getRow(rowIndex):
    row = [1]

    for i in range(rowIndex):
        new_row = [1] * (i + 2)

        for j in range(1, i + 1):
            new_row[j] = row[j - 1] + row[j]

        row = new_row

    return row


rowIndex = 3
print(getRow(rowIndex))

# Time Complexity: O(rowIndex^2) where rowIndex is the index of the row we want to generate. We generate each row based on the previous row.
# Space Complexity: O(rowIndex) since we are storing only the current row in a list.
