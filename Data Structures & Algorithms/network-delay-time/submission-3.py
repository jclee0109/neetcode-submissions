from collections import defaultdict
import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        costs = [float('inf')]*(n+1)
        costs[k] = 0
        heap = []

        for u, v, t in times:
            adj[u].append((v,t))
        
        heapq.heappush(heap, (0, k))

        while heap:
            t, node = heapq.heappop(heap)

            if t > costs[node]:
                continue

            for neighbor, weight in adj[node]:
                if costs[node] + weight < costs[neighbor]:
                    costs[neighbor] = costs[node] + weight
                    heapq.heappush(heap, (costs[neighbor], neighbor))
        
        print(costs)
        max_cost = max(costs[1:])

        return -1 if max_cost == float('inf') else max_cost




