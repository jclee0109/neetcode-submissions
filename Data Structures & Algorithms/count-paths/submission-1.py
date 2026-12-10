class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # (m+n-2)!/(m-1)!(n-1)!
        dp = [[0]*(m+n-1) for _ in range(m+n-1)]
        dp[0][0] = 1

        for i in range(1, m+n-1):
            for j in range(i+1):
                if j == 0:
                    dp[i][j] = 1
                    continue
                
                if j == i:
                    dp[i][j] = 1
                    continue
                
                dp[i][j] = dp[i-1][j-1] + dp[i-1][j]
        
        print(dp)
        return dp[m+n-2][m-1]