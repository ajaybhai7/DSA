class Solution(object):
    def maxProfit(self, prices):
        minprice = float("inf")
        maxp = 0
        currp = 0
        for price in prices: # Every price in prices 
            minprice = min(price, minprice) # Calculating minimum price 
            currp = price - minprice # What is current profit with minimum price
            maxp = max(currp, maxp) # calculating max profit
        return maxp # now returning maximum profit 

prices = [7,1,5,3,6,4]
ans = Solution().maxProfit(prices)
print(ans)