class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        dp = [[0]*(n) for _ in range(2)]
        dp[0][-1] = 0
        dp[1][-1] = prices[-1]

        for i in range(n-2, -1, -1):
            dp[0][i] = max(-prices[i] + dp[1][i+1], dp[0][i+1])

            if i == n-2:
                dp[1][i] = max(prices[i], dp[1][i+1])   
            else:
                dp[1][i] = max(prices[i] + dp[0][i+2], dp[1][i+1])        


        return dp[0][0]
