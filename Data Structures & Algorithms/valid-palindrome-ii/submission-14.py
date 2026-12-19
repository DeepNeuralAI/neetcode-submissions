class Solution:
    def validPalindrome(self, s: str) -> bool:
        n = len(s)
        l = 0
        r = n - 1

        # Brute Force - skip one letter

        for i in range(len(s)):
            candidate = s[:i] + s[i + 1:]
            if self.isPalindrome(candidate):
                return True
        
        return False
    

    def isPalindrome(self, s):
        l = 0
        r = len(s) - 1

        while l < r:
            if s[l] != s[r]:
                return False
            
            l += 1
            r -= 1
        
        return True