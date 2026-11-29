class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visited = set()
        cnt = 0

        for i in range(n):
            if i in visited:
                continue
            
            stack = [i]
            visited.add(i)

            while stack:
                node = stack.pop()

                for neighbor in adj[node]:
                    if neighbor not in visited:
                        stack.append(neighbor)
                        visited.add(neighbor)
                
            cnt += 1
        
        return cnt