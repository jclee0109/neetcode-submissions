class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(len(edges)+1)]
        
        def has_path(u, v):
            #기존에 edge사이 u, v를 잇는 path가 있는지 찾기
            # graph는 non-cyclic 가정
            stack = [u]
            visited = {u}
            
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
            if has_path(u,v):
                return [u, v]
            
            graph[u].append(v)
            graph[v].append(u)
