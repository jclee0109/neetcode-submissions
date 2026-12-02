from collections import defaultdict

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        expenses = [float('inf')]*(n+1)
        expenses[k] = 0
        
        for u, v, t in times:
            adj[u].append((v, t))
            if u == k:
                expenses[v] = t
        
        visited = set([k])
        queue = deque()
        node = k
        
        for _ in range(n-1):
            print(node)
            print(expenses)
            for v, t in adj[node]:
                expenses[v] = min(expenses[v], expenses[node]+t)

            idx = -1
            min_expenses = float('inf')
            
            for i in range(len(expenses)):
                if min_expenses > expenses[i] and i not in visited:
                    idx = i
                    min_expenses = expenses[i]
            
            if idx == -1:
                return -1

            visited.add(idx)
            node = idx
        
        return expenses[node]

            