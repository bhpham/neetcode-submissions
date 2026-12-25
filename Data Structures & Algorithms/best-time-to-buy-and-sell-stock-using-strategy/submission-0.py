'''
prices = [5,4,3] 
strategy = [1,1,0]
k = 2

5 + 4 + 0 = 9
modified = [1,0,1]

profit[1] = profit[0] + strategy[0] * prices[0] = 0 + 1 * 5 = 5
profit[2] = profit[1] + strategy[1] * prices[1] = 5 + 1 * 4 = 9
profit[3] = profit[2] + strategy[2] * prices[2] = 9 + 0 * 3 = 9

price[1] = price[0] + prices[0]
price[2] = price[1] + prices[1]
price[3] = price[2] + prices[2] 

profit = [0, 5, 9, 9]
price =  [0, 5, 9, 12]
'''


class Solution:
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        n = len(prices)
        profit = [0] * (n + 1)      # prefixSum of profit
        price = [0] * (n + 1)       # prefixSum of price
    
        for i in range(n):
            profit[i + 1] = profit[i] + strategy[i] * prices[i]
            price[i + 1] = price[i] + prices[i]

        res = profit[n] 
        for i in range(n - k + 1):
            sold = price[i + k] - price[i + k // 2]
            res = max(res, profit[n] - (profit[i + k] - profit[i]) + sold)

        return res


'''
prices = [5,4,3] 
strategy = [1,1,0]
k = 2

5 + 4 + 0 = 9
modified = [1,0,1]

profit[1] = profit[0] + strategy[0] * prices[0] = 0 + 1 * 5 = 5
profit[2] = profit[1] + strategy[1] * prices[1] = 5 + 1 * 4 = 9
profit[3] = profit[2] + strategy[2] * prices[2] = 9 + 0 * 3 = 9

price[1] = price[0] + prices[0]
price[2] = price[1] + prices[1]
price[3] = price[2] + prices[2] 

profit = [0, 5, 9, 9]
price =  [0, 5, 9, 12]

sold = 4,
res = 4, 9

TC: O(n) 
SC: O(n)
'''


