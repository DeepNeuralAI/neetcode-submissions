class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # Sort -- the first word and the last word would have the largest difference
        if not strs:
            return ""
        
        if len(strs) == 1:
            return strs[0]
        
        first = strs[0]
        res = []

        
        for j in range(len(first)):
            
            for i in range(1, len(strs)):
                
                word = strs[i]
                
                if j == len(word):
                    return ''.join(res)
                
                if word[j] != first[j]:
                    return ''.join(res)

            res.append(first[j])
            
        return ''.join(res)

    
