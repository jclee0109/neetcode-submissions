class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n-1:
            return False
        
        if len(edges) == 0:
            return n == 1
        
        # connected 되어있는지만 확인하면 됨.
        # len(edge): n-1 & connected == Tree

        adj_list = [[] for _ in range(n)]
        visited = set()
        for v1,v2 in edges:
            adj_list[v1].append(v2)
            adj_list[v2].append(v1)

        stack = [0]
        visited.add(0)

        while stack:
            node = stack.pop()
            for neighbor in adj_list[node]:
                if neighbor not in visited:
                    stack.append(neighbor)
                    visited.add(neighbor)
        
        return True if len(visited) == n else False
