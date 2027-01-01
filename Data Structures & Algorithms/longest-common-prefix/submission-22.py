class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        
        if len(strs) == 1:
            return strs[0]
        
        strs.sort()
        res = []
        
        for i, c in enumerate(strs[0]):
            last = strs[-1]
            if i == len(last) or c != last[i]:
                return ''.join(res)

            res.append(c)
        
        return ''.join(res)
        