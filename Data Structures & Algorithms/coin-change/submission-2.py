class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)

        dp = [[float('inf')]*(amount+1) for _ in range(n)]

        for i in range(n):
            coin = coins[i]

            for j in range(amount+1):
                if i == 0:
                    if j % coin == 0:
                        dp[i][j] = j // coin
                    continue

                if j-coin < 0:
                    dp[i][j] = dp[i-1][j]
                else:
                    dp[i][j] = min(dp[i][j-coin] + 1, dp[i-1][j])

        return dp[-1][-1] if dp[-1][-1] != float('inf') else -1