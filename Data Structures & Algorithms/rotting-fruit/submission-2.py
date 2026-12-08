from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1
        
        nrows = len(grid)
        ncols = len(grid[0])

        fresh = 0
        queue = deque()
        for r in range(nrows):
            for c in range(ncols):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    queue.append((r, c))
        
        time = 0
        directions = [
            (1, 0),
            (0, 1),
            (-1, 0),
            (0, -1)
        ]
        while queue and fresh > 0:
            q = len(queue)
            for i in range(q):
                (ni, nj) = queue.popleft()
                for di, dj in directions:
                    if (ni + di) < 0 or (ni + di) >= nrows or \
                        (nj + dj) < 0 or (nj + dj) >= ncols:
                        continue
                    if grid[ni+di][nj+dj] != 1:
                        continue

                    queue.append((ni+di, nj+dj))
                    grid[ni+di][nj+dj] = 2
                    fresh -= 1
            time += 1

        return time if fresh == 0 else -1
            

            