class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = prices[0]
        profit = 0
        for price in prices:
            if price - min_price > profit:
                profit = price - min_price
            if price < min_price:
                min_price = price
        return profit
