from functools import cache

class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        n, m = len(matrix), len(matrix[0])

        directions = [
            (0,1),
            (1,0),
            (0,-1),
            (-1,0)
        ]

        @cache
        def dfs(i, j) -> int:
            max_length = 0

            for di, dj in directions:
                ni = i + di
                nj = j + dj

                if (
                    0 > ni or n <= ni or
                    0 > nj or m <= nj
                ):
                    continue
                
                if matrix[ni][nj] > matrix[i][j]:
                    max_length = max(max_length, dfs(ni, nj))
            
            return max_length + 1

        return max(
            dfs(i, j)
            for i in range(n)
            for j in range(m)
        )