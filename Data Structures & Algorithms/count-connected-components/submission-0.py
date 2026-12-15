class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visit = [False] * n

        def dfs(node):
            visit[node] = True
            # temp.append(node)

            for nei in adj[node]:
                if not visit[nei]:
                    dfs(nei)


        # res = []
        count = 0
        for i in range(n):
            if not visit[i]:
                # temp = []
                
                dfs(i)
                count +=1
                # res.append(temp)
        # return len(res)
        return count