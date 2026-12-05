class Solution:
    def dfs(self, grid, i, j, visited):
        nrows = len(grid)
        ncols = len(grid[0])

        if (i < 0) or (i >= nrows) or (j < 0) or (j >= ncols):
            return

        if grid[i][j] == "0" or (i, j) in visited:
            return

        visited.add((i, j))
        directions = [
            (0, 1),
            (0, -1),
            (1, 0),
            (-1, 0)
        ]
        for di, dj in directions:
            self.dfs(grid, i+di, j+dj, visited)

    def numIslands(self, grid: List[List[str]]) -> int:

        nrows = len(grid)
        ncols = len(grid[0])
        visited = set()
        num = 0

        for i in range(nrows):
            for j in range(ncols):
                if (i, j) not in visited and grid[i][j] == "1":
                    num += 1
                    self.dfs(grid, i, j, visited)
                visited.add((i, j))
        
        return num


        