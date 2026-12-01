class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n < 0:
            return pow(1 / x, -n)
        
        return pow(x, n)

    def pow(x, n):
        if n == 1:
            return x
        
        if n == 0:
            return 1
        
        if n % 2 == 0:
            res = pow(x, n // 2)
            return res * res
        else:
            return x * pow(x, (n - 1) // 2)


        