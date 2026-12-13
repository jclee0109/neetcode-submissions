from functools import cache
class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        cnt = 0
        n = len(s)
        m = len(t)
        
        @cache
        def dfs(i,j) -> cnt:
            if j == 0:
                return 1
            print(i, j)

            dp = 0
            for ni in range(i-1, -1, -1):
                if t[j-1] == s[ni]:
                    dp += dfs(ni, j-1)
            
            return dp


        return dfs(n,m)
        