class Solution(object):
    def generate(self, numRows):
        """
        :type numRows: int
        :rtype: List[List[int]]
        """
        # hardcoded base case
        if numRows == 1:
            return [[1]]

        # hardcode in the first 2 rows
        result = [
            [1],
            [1, 1]
        ]

        # stops when all rows calculated
        while len(result) < numRows:
            # initialize with the first element, which is always 1
            curRow = [1]
            prevRow = result[-1]
            # iterate over each pair of neighboring indices: i and i + 1
            for i in range(len(result) - 1):
                # append sum of values at these indices to curRow
                curRow.append(prevRow[i] + prevRow[i + 1])
            # add last element to curRow, which is always 1
            curRow.append(1)
            # add curRow to result list
            result.append(curRow)

        return result