class Solution:
    def myPow(self, x: float, n: int) -> float:
       
        def pow(x, n):
            if n == 1:
                return x
            
            if n == 0:
                return 1.0
            
            res = pow(x, n // 2)
            if n % 2 == 0:
                return res * res
            else:
                return x * res * res
        
        if n < 0:
            return 1 / pow(x, -n)
        
        return pow(x, n)


        