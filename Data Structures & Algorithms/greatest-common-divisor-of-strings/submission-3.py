class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        n, m = len(str1), len(str2)
        k = math.gcd(n, m)

        str1_repetitions = (n // k)
        str2_repetitions = (m // k)

        if (str1_repetitions * str1[:k]) != str1:
            return ""
        
        if (str2_repetitions * str1[:k]) != str2:
            return ""
        
        return str1[:k]

        
        