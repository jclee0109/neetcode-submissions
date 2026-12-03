class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        costs = [[float('inf')]*n for _ in range(n)]
        directions = [(0,1), (1,0), (0,-1), (-1,0)]
        heap = []
        heapq.heappush(heap, (grid[0][0], 0, 0))

        while heap:
            cost, i, j = heapq.heappop(heap)

            if cost > costs[i][j]:
                continue
            
            if i == n-1 and j == n-1:
                return cost
            
            for di, dj in directions:
                ni = i + di
                nj = j + dj

                if (
                    0 > ni or ni >= n or
                    0 > nj or nj >= n
                ):
                    continue
                
                new_cost = max(cost, grid[ni][nj])

                if new_cost < costs[ni][nj]:
                    costs[ni][nj] = new_cost
                    heapq.heappush(heap,(new_cost, ni, nj))
            
        