from typing import List


class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        groups: List[List[int]] = []

        for r1 in range(m):
            for c1 in range(n):
                if land[r1][c1] == 1:
                    is_top_edge = r1 == 0 or land[r1 - 1][c1] == 0
                    is_left_edge = c1 == 0 or land[r1][c1 - 1] == 0

                    if is_top_edge and is_left_edge:
                        r2 = r1
                        while r2 + 1 < m and land[r2 + 1][c1] == 1:
                            r2 += 1

                        c2 = c1
                        while c2 + 1 < n and land[r1][c2 + 1] == 1:
                            c2 += 1

                        groups.append([r1, c1, r2, c2])

        return groups