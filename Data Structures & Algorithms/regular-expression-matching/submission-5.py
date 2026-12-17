class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        patterns = []

        for c in p:
            if c == "*":
                patterns[-1] += c
            else:
                patterns.append(c)
        
        n, m = len(patterns), len(s)
        dp = [[False] * (m + 1) for _ in range(n + 1)]
        dp[n][m] = True

        for i in range(n-1,-1,-1):
            pattern = patterns[i]
            c = pattern[0]
            is_star = len(pattern) == 2

            dp[i][m] = is_star and dp[i+1][m]

            for j in range(m-1, -1, -1):
                match = c == s[j] or c =="."

                if is_star:
                    dp[i][j] = dp[i+1][j] or (
                        match and dp[i][j+1]
                    )
                else:
                    dp[i][j] = match and dp[i+1][j+1]
        return dp[0][0]