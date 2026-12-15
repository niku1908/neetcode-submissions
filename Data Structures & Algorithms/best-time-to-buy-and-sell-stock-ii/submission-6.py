class Solution:

    def solve(self, prices,index,buy,dp):
        if index>=len(prices):
            return 0
        if dp[buy][index]!=-1:
            return dp[buy][index]

        if buy:
            take = -prices[index]+self.solve(prices, index+1, 0,dp)
            skip = self.solve(prices, index+1, 1,dp)
            ans =  max(take, skip)
        else:
            sell = prices[index]+self.solve(prices, index+1, 1,dp)
            skip = self.solve(prices, index+1, 0,dp)

            ans = max(sell, skip)
        dp[buy][index]=ans
        return dp[buy][index]

    def maxProfit(self, prices: List[int]) -> int:
        dp = [[-1 for i in range(len(prices)+1)] for i in range(3)]
        return self.solve(prices, 0,1, dp)