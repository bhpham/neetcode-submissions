class Solution:
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        n = len(prices)
        profit = [0] * (n + 1)
        price = [0] * (n + 1)

        for i in range(n):
            profit[i + 1] = profit[i] + strategy[i] * prices[i]
            price[i + 1] = price[i] + prices[i]

        res = profit[n]
        for i in range(n - k + 1):
            sold = price[i + k] - price[i + k // 2]
            res = max(res, profit[n] - (profit[i + k] - profit[i]) + sold)
        
        return res
