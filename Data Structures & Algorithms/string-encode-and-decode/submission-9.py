class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            length = len(s)
            res.append(f'{length}#{s}')
        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        l = r = 0
        res = []
        
        while r < len(s):
            l = r
            
            while s[r] != '#':
                r += 1
            length = int(s[l : r])
            r += 1
            res.append(s[r : r + length])
            r = r + length
            
        
        return res
        
