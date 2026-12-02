class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix), len(matrix[0])
        
        rows = set()
        cols = set()

        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    rows.add(r)
                    cols.add(c)
        

        for r in range(ROWS):
            for c in range(COLS):
                if r in rows:
                    matrix[r][c] = 0
                
                if c in cols:
                    matrix[r][c] = 0
        
        return None


        
        