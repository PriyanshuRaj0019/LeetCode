from collections import deque
from typing import List


class Solution:
    def closedIsland(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def flood_fill(sr: int, sc: int) -> None:
            queue = deque([(sr, sc)])
            grid[sr][sc] = 1
            while queue:
                r, c = queue.popleft()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 0:
                        grid[nr][nc] = 1
                        queue.append((nr, nc))

        # 1. Sink all land connected to the borders
        for r in range(m):
            if grid[r][0] == 0:
                flood_fill(r, 0)
            if grid[r][n - 1] == 0:
                flood_fill(r, n - 1)
        for c in range(n):
            if grid[0][c] == 0:
                flood_fill(0, c)
            if grid[m - 1][c] == 0:
                flood_fill(m - 1, c)

        # 2. Count remaining closed islands
        closed_count = 0
        for r in range(1, m - 1):
            for c in range(1, n - 1):
                if grid[r][c] == 0:
                    closed_count += 1
                    flood_fill(r, c)

        return closed_count