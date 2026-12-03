class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == '0' or num2 == '0':
            return '0'

        n, m = len(num1), len(num2)
        res = [0] * (n + m + 1)
        num1 = num1[::-1]
        num2 = num2[::-1]

        for i in range(len(num1)):
            for j in range(len(num2)):
                product = int(num1[i]) * int(num2[j])
                tempSum = product + res[i + j]
                res[i + j] = (tempSum % 10)
                res[i + j + 1] += tempSum // 10
               
        
        i = 0
        res.reverse()
        while i < len(res) and res[i] == 0:
            i += 1
        
        return ''.join(map(str, res[i:]))


            
        