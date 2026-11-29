class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(len(edges)+1)]
        
        def is_cycle(graph:List[List[int]], edge:List[int]):
            #기존에 edge사이 u, v를 잇는 path가 있는지 찾기
            # graph는 non-cyclic 가정
            u, v = edge
            stack = [u]
            visited = set()
            
            while stack:
                node = stack.pop()

                for neighbor in graph[node]:
                    if neighbor == v:
                        return True
                    
                    if neighbor not in visited:
                        stack.append(neighbor)
                        visited.add(neighbor)
            
            return False
        
        for u,v in edges:
            if is_cycle(adj, [u,v]):
                return [u, v]
            
            adj[u].append(v)
            adj[v].append(u)
