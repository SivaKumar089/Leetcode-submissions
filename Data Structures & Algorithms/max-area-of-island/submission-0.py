class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        maxisland = 0

        def visit(row, col):

            if 0 <= row < n and 0 <= col < m and grid[row][col] == 1:
                grid[row][col] = 2
                dx = [1, -1, 0, 0]
                dy = [0, 0, 1, -1]
                area = 1
                for i in range(4):
                    area += visit(row + dx[i] , col + dy[i])
                return area
            return 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    
                    maxisland = max(maxisland, visit(i, j))    
        return maxisland
