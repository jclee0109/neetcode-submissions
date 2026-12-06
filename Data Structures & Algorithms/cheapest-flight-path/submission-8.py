import heapq
from collections import defaultdict

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]],
                          src: int, dst: int, k: int) -> int:

        adj = defaultdict(list)

        

        for u, v, price in flights:
            adj[u].append((v, price))

        dist = [[float('inf')] * n for _ in range(k + 2)]
        dist[0][src] = 0

        heap = [(0, src, 0)]  # cost, node, flights_used

        while heap:
            cost, node, used = heapq.heappop(heap)

            if cost > dist[used][node]:
                continue

            if node == dst:
                return cost

            if used == k + 1:
                continue

            for neighbor, price in adj[node]:
                new_cost = cost + price

                if new_cost < dist[used + 1][neighbor]:
                    dist[used + 1][neighbor] = new_cost

                    heapq.heappush(
                        heap, (new_cost, neighbor, used + 1)
                    )

        return -1