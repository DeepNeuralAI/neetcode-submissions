class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = strs[0]
        res = []
        i = 0

        while i < len(prefix):
            for word in strs[1:]:
                if i == len(word) or word[i] != prefix[i]:
                    return ''.join(res)
            res.append(prefix[i])
            i += 1
        
        return ''.join(res)
                
    
