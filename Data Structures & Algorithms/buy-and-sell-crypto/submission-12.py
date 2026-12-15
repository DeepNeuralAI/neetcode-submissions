class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Sliding Window
        l = r = total = 0
        
        while r < len(prices):
            if prices[r] < prices[l]:
                l = r
            
            total = max(total, prices[r] - prices[l])
            r += 1
        
        return total