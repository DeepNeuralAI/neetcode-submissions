class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # Sort -- the first word and the last word would have the largest difference
        if not strs:
            return ""
        
        if len(strs) == 1:
            return strs[0]
        
        strs.sort()
        first, last = strs[0], strs[len(strs) - 1]

        i = 0
        res = []
        while i < len(first):
            if i == len(last) or last[i] != first[i]:
                return ''.join(res)
            
            res.append(first[i])
            i += 1
        
        return ''.join(res)

    
