class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) <= 1:
            return 0
        
        buy = 0
        sell = 1
        best_profit = 0
        price_buy = prices[0]
        
        while sell < len(prices):
            if prices[buy] < prices[sell]:
                profit = prices[sell] - prices[buy] 
                best_profit = max(best_profit, profit)
            else:
                buy = sell
            sell += 1

        return best_profit

        