class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        nodes = set(range(n))
        adj = [[] for _ in range(n)]
        
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        cnt = 0
        visited = set()

        while len(nodes) > 0:
            node = next(iter(nodes))
            stack = [node]
            nodes.remove(node)
            visited.add(node)
            
            while stack:
                node = stack.pop()

                for neighbor in adj[node]:
                    if neighbor not in visited:
                        stack.append(neighbor)
                        visited.add(neighbor)
                        nodes.remove(neighbor)
            
            cnt += 1
    
        return cnt
                
        
            
                    
        