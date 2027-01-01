class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = prices[0]
        maximum = 0

        for price in prices:
            if price < low:
                low = price
            if (price - low) > maximum:
                maximum = price - low
        
        return maximum