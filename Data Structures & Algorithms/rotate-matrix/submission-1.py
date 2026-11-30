class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix), len(matrix[0])
        self.transpose(matrix)
        self.reverse(matrix)


    def transpose(self, matrix):
        ROWS, COLS = len(matrix), len(matrix[0])
        for r in range(ROWS):
            for c in range(r + 1, COLS):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]

    
    def reverse(self, matrix):
        ROWS, COLS = len(matrix), len(matrix[0])

        for row in matrix:
            row.reverse()
    
            
    
