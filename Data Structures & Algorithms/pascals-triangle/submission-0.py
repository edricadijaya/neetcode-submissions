class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        row = [1]
        result = []
        for _ in range(numRows):
            result.append(row)
            newrow = [1]
            for i in range(1, len(row)):
                newrow.append(row[i] + row[i-1])
            newrow.append(1)
            row = newrow

        return result