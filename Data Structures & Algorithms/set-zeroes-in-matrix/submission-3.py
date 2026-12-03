class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix), len(matrix[0])
        rowFlag = colFlag = False
        

        # Space Optimized
        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    if r == 0:
                        rowFlag = True
                    
                    if c == 0:
                        colFlag = True

                    matrix[0][c] = 0
                    matrix[r][0] = 0
        
        for r in range(1, ROWS):
            for c in range(1, COLS):
                if (matrix[0][c] == 0) or (matrix[r][0] == 0):
                    matrix[r][c] = 0
        
        if rowFlag:
            for c in range(COLS):
                matrix[0][c] = 0
        
        if colFlag:
            for r in range(ROWS):
                matrix[r][0] = 0

        








        
        