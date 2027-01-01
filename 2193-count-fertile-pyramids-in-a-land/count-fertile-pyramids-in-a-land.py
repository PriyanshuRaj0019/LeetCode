from typing import List


class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count_upright(mat: List[List[int]]) -> int:
            m, n = len(mat), len(mat[0])
            prev = mat[-1][:]
            total = 0

            for r in range(m - 2, -1, -1):
                curr = mat[r][:]
                for c in range(1, n - 1):
                    if curr[c] == 1:
                        h = 1 + min(prev[c - 1], prev[c], prev[c + 1])
                        curr[c] = h
                        total += h - 1
                prev = curr

            return total

        return count_upright(grid) + count_upright(grid[::-1])