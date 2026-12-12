class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        m = amount

        dp = [[0]*(m+1) for _ in range(n)]
        
        for i in range(n):
            for j in range(0, m+1):
                if j == 0:
                    dp[i][j] = 1
                if i == 0 and j%coins[i] == 0:
                    dp[i][j] = 1
                else:
                    if j-coins[i] >= 0:
                        dp[i][j] = dp[i][j-coins[i]] + dp[i-1][j]
                    else:
                        dp[i][j] = dp[i-1][j]

        return dp[-1][-1]

