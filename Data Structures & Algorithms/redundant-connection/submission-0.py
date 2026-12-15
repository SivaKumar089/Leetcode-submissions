class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        adj =[[] for _ in range( n + 1)]
        in_degree = [0] * (n + 1)
        q = deque()

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
            in_degree[u] +=1
            in_degree[v] +=1

        for i in range(1, n + 1):
            if in_degree[i] == 1:
                q.append(i)
            
        
        while q:
            node = q.popleft()
            in_degree[node] -=1

            for nei in adj[node]:
                in_degree[nei] -=1
                if in_degree[nei] == 1:
                    q.append(nei)

        for u, v in reversed(edges):
            if in_degree[u] == 2 and in_degree[v]:
                return [u, v]
        
        return []
            