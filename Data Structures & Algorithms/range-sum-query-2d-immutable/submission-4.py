class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        # Get dimensions of matrix
        ROWS, COLS = len(matrix), len(matrix[0])
        # Initialize prefix matrix with all 0's and pad to avoid out of bound errors
        self.sumMat = []
        for r in range(ROWS + 1):
            # Create each new row
            rows = []
            for c in range(COLS + 1):
                # Create each new column and append each row as list
                rows.append(0)
            self.sumMat.append(rows)

        # Create our prefixed matrix with the sums in each spot
        for r in range(ROWS):
            prefix = 0
            for c in range(COLS):
                prefix += matrix[r][c]
                above = self.sumMat[r][c + 1]
                self.sumMat[r + 1][c + 1] = prefix + above

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        # Offset since we have placeholder 0's
        r1, c1, r2, c2 = row1 + 1, col1 + 1, row2 + 1, col2 + 1 
        
        bottomRight = self.sumMat[r2][c2]
        above = self.sumMat[r1 - 1][c2]
        left = self.sumMat[r2][c1 - 1]
        topLeft = self.sumMat[r1 - 1][c1 - 1]

        # Readd top left since it gets removed twice
        return bottomRight - above - left + topLeft
