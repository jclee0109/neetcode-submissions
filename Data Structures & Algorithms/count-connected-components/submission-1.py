class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        remaining = set(range(n))
        adj = [[] for _ in range(n)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        cnt = 0
        
        while remaining:
            stack = [remaining.pop()]

            while stack:
                node = stack.pop()

                for neighbor in adj[node]:
                    if neighbor in remaining:
                        stack.append(neighbor)
                        remaining.remove(neighbor)
            
            cnt+=1
        
        return cnt
