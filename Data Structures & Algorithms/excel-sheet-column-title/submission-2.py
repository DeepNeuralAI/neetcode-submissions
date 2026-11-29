class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        # Mod 26
        res = []
        
        while columnNumber:
            columnNumber -= 1
            remainder = columnNumber % 26
            columnNumber //= 26
            res.append(chr(remainder + ord('A')))
        
        return ''.join(reversed(res))
        

            

        