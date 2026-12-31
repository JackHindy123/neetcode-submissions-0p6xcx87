class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        max_profit = 0

        while l<=r and r<len(prices):
            profit = prices[r] - prices[l]
            if prices[r] >= prices[l]:
                r+=1
            else:
                l+=1

            max_profit = max(max_profit, profit)
        return max_profit