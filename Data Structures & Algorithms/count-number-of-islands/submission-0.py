class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ncols = len(grid[0])
        nrows = len(grid)

        visited = set()
        num = 0
        for i in range(nrows):
            for j in range(ncols):
                if ((i, j) not in visited) and grid[i][j] == "1":
                    num += 1
                    self.dfs(grid, i, j, nrows, ncols, visited)
        
        return num
        
    def dfs(self, grid, i, j, nrows, ncols, visited):
        if (i >= nrows) or (i < 0) or (j >= ncols) or (j < 0):
            return
        
        if grid[i][j] == '0':
            return

        if (i, j) in visited:
            return 
            
        visited.add((i, j))

        directions = [
            (0, 1),
            (0, -1),
            (1, 0), 
            (-1, 0)
        ]
        for di, dj in directions:
            self.dfs(grid, i + di, j + dj, nrows, ncols, visited)

        