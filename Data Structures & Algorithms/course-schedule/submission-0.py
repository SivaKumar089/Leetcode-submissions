
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        in_degree = [0] * numCourses
        adj = [[] for _ in range(numCourses)]
        q = deque()
        count = 0
        for u, v in prerequisites:
            adj[v].append(u)
            in_degree[u] +=1
        
        for i in range(numCourses):
            if in_degree[i] == 0:
                q.append(i)
            
        
        while q:
            node = q.popleft()
            count +=1

            for neighbor in adj[node]:
                in_degree[neighbor] -=1
                if in_degree[neighbor] == 0:
                    q.append(neighbor)
        
        return count == numCourses