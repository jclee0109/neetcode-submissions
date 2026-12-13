from functools import cache

class Solution:
    def numDistinct(self, s: str, t: str) -> int:

        @cache
        def dfs(i, j):
            if j == 0:
                return 1

            if i < j:
                return 0

            count = dfs(i - 1, j)

            if s[i - 1] == t[j - 1]:
                count += dfs(i - 1, j - 1)

            return count

        return dfs(len(s), len(t))