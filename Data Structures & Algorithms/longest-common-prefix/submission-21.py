class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        
        if len(strs) == 1:
            return strs[0]
        
        first = strs[0]
        res = []

        for i, c in enumerate(first):
            for word in strs[1:]:
                if i == len(word) or word[i] != first[i]:
                    return ''.join(res)
            
            res.append(first[i])


        return ''.join(res)
        
        