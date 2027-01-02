class Solution:
    def maxJumps(self, arr: list[int], d: int) -> int:
        n = len(arr)
        dp = [1] * n

        for i in sorted(range(n), key=arr.__getitem__):
            best = 1
            for step in (1, -1):
                for dist in range(1, d + 1):
                    j = i + step * dist
                    if not (0 <= j < n) or arr[j] >= arr[i]:
                        break
                    if dp[j] + 1 > best:
                        best = dp[j] + 1
            dp[i] = best

        return max(dp)