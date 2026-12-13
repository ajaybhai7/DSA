class Solution(object):
    def maxProfit(self, prices):
        minprice = float("inf")
        maxp = 0
        currp = 0
        for price in prices:
            minprice = min(price, minprice)
            currp = price - minprice
            maxp = max(currp, maxp)
        return [minprice, maxp]

prices = [7,1,5,3,6,4]
ans = Solution().maxProfit(prices)
print(ans)