# 히어홀즈 알고리즘 (dfs로 끝까지 탐색 후, 더이상 갈 데가 없으면 마지막)
# Euler 알고리즘에 따르면, outdegree - indegree = 1, indegree-outdegree = 1인거 딱 하나씩 존재할때
# 중간노드들은 indegree = outdegree 모두 같음
# dfs로 하나씩 쭉 탐색하다가, 더이상 갈 곳이 없으면 결과 저장 (dfs라 순서가 맞음)
from collections import defaultdict

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = defaultdict(list)
        for u,v in tickets:
            adj[u].append(v)
        
        for node in adj:
            adj[node].sort(reverse=True)
        
        result = []
        stack = ["JFK"]

        while stack:
            node = stack[-1]

            if adj[node]:
                stack.append(adj[node].pop())
            else:
                result.append(stack.pop())
        
        result.reverse()
        return result

        