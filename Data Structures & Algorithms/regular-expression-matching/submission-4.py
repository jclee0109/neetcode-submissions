class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        patterns = []

        for i in range(len(p)):
            if p[i] == "*":
                c = patterns.pop()
                patterns.append(c+p[i])
            else:
                patterns.append(p[i])
        
        n = len(patterns)
        m = len(s)

        dp = [[False]*(m+1) for _ in range(n+1)]
        dp[-1][-1] = True

        for i in range(n-1, -1, -1):
            for j in range(m-1, -1, -1):
                pattern = patterns[i]
                c = pattern[0]
                if len(pattern) == 2: # "*" exist
                    dp[i][m] = dp[i+1][m]
                    if c == s[j] or c == ".":
                        dp[i][j] = dp[i+1][j] or dp[i][j+1]
                    else:
                        dp[i][j] = dp[i+1][j] # exclude this star

                elif c == ".":
                    dp[i][j] = dp[i+1][j+1]
                
                else:
                    dp[i][m] = False
                    if c == s[j]:
                        dp[i][j] = dp[i+1][j+1]

        return dp[0][0]
                


