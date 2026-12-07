import heapq
from collections import defaultdict

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]],
                          src: int, dst: int, k: int) -> int:

        adj = defaultdict(list)
        
        dist = [[float('inf')] * n for _ in range(k + 2)]
        dist[0][src] = 0

        for u, v, c in flights:
            adj[u].append((v,c))
        
        heap = [(0, src, 0)] # cost, node, passed

        while heap:
            cost, node, passed = heapq.heappop(heap)

            if cost > dist[passed][node]:
                continue
            
            if node == dst:
                return cost

            if passed == k+1:
                continue

            for neighbor, price in adj[node]:
                new_cost = cost + price
                if new_cost < dist[passed+1][neighbor]:
                    dist[passed + 1][neighbor] = new_cost
                    heapq.heappush(
                        heap, (new_cost, neighbor, passed + 1)
                    )        
        
        return -1