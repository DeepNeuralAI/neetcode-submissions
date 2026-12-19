class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Sliding Window
        if not prices or len(prices) == 1:
            return 0
        
        l = r = 0
        res = 0
        while r < len(prices):
            res = max(res, prices[r] - prices[l])

            if prices[r] < prices[l]:
                l = r
            
            r += 1
        
        return res