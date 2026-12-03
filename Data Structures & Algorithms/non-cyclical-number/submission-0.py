class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        seen.add(n)
        
        while True:
            if n == 1:
                return True
            
            total = 0
            while n:
                digit = n % 10
                total += digit ** 2
                n = n // 10

            if total in seen:
                return False
            
            seen.add(total)
            n = total
        
        return False
