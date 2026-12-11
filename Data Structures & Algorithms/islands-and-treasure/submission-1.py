class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        n = len(grid)
        m = len(grid[0])
        visit = set()
        q = deque()

        def traval(row, col):
            
            if row < 0 or col < 0 or row == n or col == m or (row, col) in visit or grid[row][col] == -1:
                return
            visit.add((row, col))
            q.append([row, col])


        for r in range(n):
            for c in range(m):
                if grid[r][c] == 0:
                    visit.add((r, c))
                    q.append([r, c])
        
        dist = 0
        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist
                dx = [1, -1, 0, 0]
                dy = [0, 0, 1, -1]
                for i in range(4):
                    traval(r + dx[i], c + dy[i])
            dist +=1
