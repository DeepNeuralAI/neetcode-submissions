class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = 1
        i = len(digits) - 1
        res = []

        while i >= 0 or carry:
            value = ((digits[i] if i >= 0 else 0) + carry)
            digit = value % 10
            carry = (value // 10)
            res.append(digit)
            i -= 1
        
        res.reverse()
        return res


        