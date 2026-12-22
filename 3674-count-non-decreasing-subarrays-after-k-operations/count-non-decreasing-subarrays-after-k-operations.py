from collections import deque


class Solution:
    def countNonDecreasingSubarrays(self, nums: list[int], k: int) -> int:
        n = len(nums)
        dq: deque[int] = deque()  # decreasing values? No: stores indices with non-decreasing values
        # Maintain suffix maximums for shrinking r by tracking contributions via a deque of (l_or_idx)
        # Using a stack/deque of [idx, count] for left-to-right / right-to-left cost:
        ans = 0
        cost = 0
        r = n - 1

        # Store indices in decreasing order of nums[i] to know how many elements each max covers
        mono: deque[int] = deque()
        # Keep an array of each index's current target height in [l, r] via lazy/segment tracking
        # is unnecessary if we maintain a deque of [left_idx, right_idx, val] intervals.
        intervals: deque[list[int]] = deque()  # disjoint [a, b] covering [l, r], max is nums[a]

        for l in range(n - 1, -1, -1):
            cur_l = l
            cur_r = l
            val = nums[l]

            # Merge intervals whose max <= val
            while intervals and nums[intervals[-1][0]] <= val:
                a, b = intervals.pop()
                cost += (val - nums[a]) * (b - a + 1)
                cur_r = b

            intervals.append([cur_l, cur_r])

            while cost > k:
                # Pop one element from the right end r
                a, b = intervals[0]
                # Since intervals cover [l, r] in increasing order, r is inside the first interval [a, b]
                #Wait: intervals are pushed from l=n-1 down to 0, so intervals[-1] starts at l,
                # and intervals[0] ends at r.
                cost -= nums[a] - nums[r]
                if a == b:
                    intervals.popleft()
                else:
                    intervals[0][1] -= 1
                r -= 1

            ans += r - l + 1

        return ans