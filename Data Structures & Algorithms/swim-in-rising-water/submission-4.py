class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        directions = [
            (0,1),
            (1,0),
            (0,-1),
            (-1,0)
        ]

        n = len(grid)
        costs = [[float('inf')]*n for _ in range(n)]
        costs[0][0] = grid[0][0]

        heap = []
        heapq.heappush(heap, (grid[0][0], (0,0)))

        while heap:
            cost, node = heapq.heappop(heap)
            i, j = node[0], node[1]

            if cost > costs[n-1][n-1]:
                continue

            for di, dj in directions:
                ni = i + di
                nj = j + dj

                if (
                    0 > ni or ni >= n or
                    0 > nj or nj >= n or
                    costs[ni][nj] != float('inf')
                ):
                    continue

                new_cost = max(costs[i][j], grid[ni][nj])
                costs[ni][nj] = min(costs[ni][nj], new_cost)
                heapq.heappush(heap, (costs[ni][nj], (ni, nj)))
        
        return costs[n-1][n-1]