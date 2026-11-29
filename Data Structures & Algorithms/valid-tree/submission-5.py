class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) == 0:
            return n == 1
            
        visited = [False]*n
        stack = []
        adj = [[False]*n for _ in range(n)]

        for start, end in edges:
            adj[start][end] = True
            adj[end][start] = True

        root = edges[0]
        stack.append(root[0])
        visited[root[0]] = True
        cnt = 1

        while stack:
            node = stack.pop()

            for i, neighbor in enumerate(adj[node]):
                if neighbor:
                    if visited[i]:
                        return False

                    stack.append(i)
                    adj[node][i] = False
                    adj[i][node] = False
                    visited[i] = True
                    cnt += 1
        
        return True if cnt == n else False



            