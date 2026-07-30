class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(len(prices)):
            j = i + 1
            for j in range(i + 1, len(prices)):
                buy = prices[i]
                sell = prices[j]
                profit = max(profit, sell - buy)
        return profit

            