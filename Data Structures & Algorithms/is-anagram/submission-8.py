class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        len_s, len_t = len(s), len(t)

        if len_s != len_t:
            return False
        
        count_s, count_t = defaultdict(int), defaultdict(int)

        for i in range(len(s)):
            count_s[s[i]] += 1
            count_t[t[i]] += 1
        
        
        for c in count_s:
            if count_t[c] != count_s[c]:
                return False

        return True
        