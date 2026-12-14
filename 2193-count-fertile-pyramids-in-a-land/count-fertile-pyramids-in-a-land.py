class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count_upright(matrix: List[List[int]]) -> int:
            m, n = len(matrix), len(matrix[0])
            total = 0
            # Initialize dp with the bottom-most row
            dp = matrix[-1][:]

            for r in range(m - 2, -1, -1):
                curr = matrix[r][:]
                for c in range(1, n - 1):
                    if curr[c] == 1:
                        curr[c] = 1 + min(dp[c - 1], dp[c], dp[c + 1])
                        total += curr[c] - 1
                dp = curr

            return total

        return count_upright(grid) + count_upright(grid[::-1])