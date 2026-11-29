class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree = [0]*numCourses
        dependency = {}

        for second, first in prerequisites:
            indegree[second] += 1
            dependency[first] = dependency.get(first, [])
            dependency[first].append(second)            

        result = []
        queue = deque()

        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)
        
        while queue:
            course = queue.popleft()
            result.append(course)
            relations = dependency.get(course, [])
            for rel in relations:
                indegree[rel] -= 1
                if indegree[rel] == 0:
                    queue.append(rel)
            
        return result if len(result) == numCourses else []

