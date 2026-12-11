class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        n = len(grid)
        m = len(grid[0])
        visit = set()
        q = deque()

        def addcell(row, col):
            
            if row < 0 or col < 0 or row == n or col == m or (row, col) in visit or grid[row][col] == -1:
                return
            q.append([row, col])
            visit.add((row, col))

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 0:
                    q.append([i, j])
                    visit.add((i, j))

        
        dist = 0
        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist
                dx = [1, -1, 0, 0]
                dy = [0, 0, 1, -1]

                for i in range(4):
                    addcell(r + dx[i], c + dy[i])

            dist +=1