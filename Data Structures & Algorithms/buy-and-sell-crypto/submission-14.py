class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Dynamic Programming
        if not prices or len(prices) == 1:
            return 0
        
        low = prices[0]
        res = 0
        for p in prices:
            low = min(low, p)
            res = max(res, p - low)
        
        return res
        