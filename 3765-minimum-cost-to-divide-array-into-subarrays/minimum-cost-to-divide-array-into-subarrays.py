class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        total_c = C[n]
        dp = [0] * (n + 1)

        for r in range(1, n + 1):
            p_r = P[r]
            c_r = C[r]
            best = float("inf")
            for l in range(r):
                val = dp[l] + p_r * (c_r - C[l]) + k * (total_c - C[l])
                if val < best:
                    best = val
            dp[r] = best

        return dp[n]