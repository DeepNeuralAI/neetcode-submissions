class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0
        # Dynamic Programming
        low = high = prices[0]
        total = 0

        for i in range(1, len(prices)):
            low = min(low, prices[i])
            total = max(total, prices[i] - low)
        
        return total
