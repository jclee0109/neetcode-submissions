class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        parent = list(range(n+1))

        def find(u:int)->int:
            while parent[u] != u:
                u = parent[u]
            
            return parent[u]
        
        def union(u:int, v:int) ->bool:
            root_u = find(u) # parent(u)
            root_v = find(v)

            if root_u == root_v:
                return False

            parent[root_v] = root_u

            return True
        
        for u, v in edges:
            if not union(u, v):
                return [u, v]
        
        
