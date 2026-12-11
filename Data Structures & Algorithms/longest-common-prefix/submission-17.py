class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        n = len(strs)
        first_word = strs[0]
        res = []

        for i in range(len(first_word)):
            for j in range(1, n):
                if i == len(strs[j]) or strs[j][i] != first_word[i]:
                    return ''.join(res)
                
            res.append(first_word[i])
        
        return ''.join(res)
