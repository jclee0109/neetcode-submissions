class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        min_dist = [float("inf")] * n
        min_dist[0] = 0

        visited = [False] * n
        total = 0

        for _ in range(n):
            node = -1

            # 연결 비용이 가장 적은 노드
            for i in range(n):
                if visited[i]:
                    continue
                
                if node == -1 or min_dist[i] < min_dist[node]:
                    node = i

            visited[node] = True
            total += min_dist[node]

            x1, y1 = points[node]

            for neighbor in range(n):
                if visited[neighbor]:
                    continue
                
                x2, y2 = points[neighbor]
                cost = abs(x1-x2) + abs(y1-y2)
                if min_dist[neighbor] > cost:
                    min_dist[neighbor] = cost

        return total