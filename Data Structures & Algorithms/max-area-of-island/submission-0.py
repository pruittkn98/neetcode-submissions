from collections import deque

class Solution:

    def bfs(self, grid, i, j, ncols, nrows, visited):

        area = 1

        queue = deque()
        queue.append((i, j))
        visited.add((i, j))

        directions = [
            (0, 1),
            (0, -1),
            (1, 0),
            (-1, 0)
        ]

        while queue:
            head = queue.popleft()
            ni = head[0]
            nj = head[1]

            for di, dj in directions:
                if (ni + di < 0) or (ni + di >= nrows) or (nj + dj < 0) or (nj + dj >= ncols):
                    continue
                if (ni + di, nj + dj) in visited:
                    continue
                visited.add((ni + di, nj + dj))
                if grid[ni + di][nj + dj] == 0:
                    continue
                    
                queue.append((ni + di, nj + dj))
                area += 1

        return area

    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        nrows = len(grid)
        ncols = len(grid[0])
        max_area = 0
        visited = set()

        for i in range(nrows):
            for j in range(ncols):
                if (i, j) not in visited and grid[i][j] == 1:
                    new_area = self.bfs(grid, i, j, ncols, nrows, visited)
                    if new_area > max_area:
                        max_area = new_area
            
        return max_area









        