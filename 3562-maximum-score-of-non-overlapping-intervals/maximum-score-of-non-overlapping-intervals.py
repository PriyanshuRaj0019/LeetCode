from bisect import bisect_right
from typing import List


class Solution:
    def maximumWeight(self, intervals: List[List[int]]) -> List[int]:
        n = len(intervals)
        arr = sorted((l, r, w, i) for i, (l, r, w) in enumerate(intervals))
        starts = [x[0] for x in arr]

        # dp[i][k] = (neg_score, sorted_indices_tuple) using at most k intervals from arr[i:]
        dp = [[(0, ())] * 5 for _ in range(n + 1)]

        for i in range(n - 1, -1, -1):
            l, r, w, idx = arr[i]
            nxt = bisect_right(starts, r)

            for k in range(1, 5):
                skip = dp[i + 1][k]

                prev_neg_score, prev_indices = dp[nxt][k - 1]
                take = (prev_neg_score - w, tuple(sorted(prev_indices + (idx,))))

                dp[i][k] = skip if skip < take else take

        return list(dp[0][4][1])