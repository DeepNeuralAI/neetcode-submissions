class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix), len(matrix[0])
        self.transpose(matrix)
        self.reverse(matrix)


    def transpose(self, matrix):
        ROWS, COLS = len(matrix), len(matrix[0])
        for r in range(1, ROWS):
            for c in range(r):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]

    
    def reverse(self, matrix):
        ROWS, COLS = len(matrix), len(matrix[0])

        for row in range(ROWS):
            left, right = 0, COLS - 1
            while left < right:
                matrix[row][left], matrix[row][right] = matrix[row][right], matrix[row][left]
                left += 1
                right -= 1
    
