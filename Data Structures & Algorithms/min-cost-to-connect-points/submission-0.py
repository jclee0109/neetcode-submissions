class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # greedy로 풀고, 지금 그래프에서 연결되어있는 not visited 중에 가장 minimum을 고르자.
        # union find로도 가능하려나? 근데 일단 connected 유지한채로 이어보자.
        n = len(points)
        dist = [[0]*n for _ in range(n)]
        min_edge_value = float('inf')
        min_edge = (0,0)
        heap = []

        for i in range(n-1):
            for j in range(i+1, n):
                dist[i][j] = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                dist[j][i] = dist[i][j]
                if dist[i][j] < min_edge_value:
                    min_edge_value = dist[i][j]
                    min_edge = (i,j)
        
        heapq.heappush(heap, (min_edge_value, min_edge[0], min_edge[1]))
        visited = set([min_edge[0]])
        total = 0
                
        while heap:
            min_edge_value, u, v = heapq.heappop(heap)

            if v in visited:
                continue

            visited.add(v)
            total += min_edge_value

            for i, u_edge in enumerate(dist[u]):
                if i not in visited:
                    heapq.heappush(heap, (u_edge, u, i))
            
            for i, v_edge in enumerate(dist[v]):
                if i not in visited:
                    heapq.heappush(heap, (v_edge, v, i))

        return total