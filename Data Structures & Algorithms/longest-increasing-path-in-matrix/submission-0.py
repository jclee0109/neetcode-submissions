class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        n = len(matrix)
        m = len(matrix[0])
        heap = []
        dp = [[0]*m for _ in range(n)]
        # heap으로 작은 순서부터 i,j 뽑기
        for i in range(n):
            for j in range(m):
                heap.append((matrix[i][j], i, j))
        
        directions = [
            (0, 1),
            (1, 0),
            (0, -1),
            (-1, 0)
        ]
        
        heapq.heapify(heap)
        max_total = 0
        # heap에서 하나씩 뽑으면서 주변에 확장할 수 있는 거에 max를 dp로

        while heap:
            value, i, j = heapq.heappop(heap)

            max_tmp = 0
            for di, dj in directions:
                ni = i + di
                nj = j + dj

                if (0 > ni or n <= ni or
                    0 > nj or m <= nj
                ):
                    continue

                if matrix[ni][nj] < matrix[i][j]:
                    max_tmp = max(max_tmp, dp[ni][nj])
            
            # dp 채워질때마다 Max 비교하면서 max 초기화
            dp[i][j] = max_tmp + 1
            max_total = max(max_total, dp[i][j])

        return max_total        


