from typing import List


class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)

        # Flat 1-indexed Lazy Segment Tree for range add & range sum
        tree_sum = [0] * (4 * n)
        lazy = [0] * (4 * n)

        def push_down(node: int, left_len: int, right_len: int) -> None:
            if lazy[node] != 0:
                val = lazy[node]
                left_child = node << 1
                right_child = left_child | 1

                tree_sum[left_child] += val * left_len
                lazy[left_child] += val

                tree_sum[right_child] += val * right_len
                lazy[right_child] += val

                lazy[node] = 0

        def update(node: int, start: int, end: int, l: int, r: int) -> None:
            if l <= start and end <= r:
                tree_sum[node] += end - start + 1
                lazy[node] += 1
                return

            mid = (start + end) >> 1
            push_down(node, mid - start + 1, end - mid)

            if l <= mid:
                update(node << 1, start, mid, l, r)
            if r > mid:
                update((node << 1) | 1, mid + 1, end, l, r)

            tree_sum[node] = tree_sum[node << 1] + tree_sum[(node << 1) | 1]

        def query(node: int, start: int, end: int, l: int, r: int) -> int:
            if l <= start and end <= r:
                return tree_sum[node]

            mid = (start + end) >> 1
            push_down(node, mid - start + 1, end - mid)

            res = 0
            if l <= mid:
                res += query(node << 1, start, mid, l, r)
            if r > mid:
                res += query((node << 1) | 1, mid + 1, end, l, r)
            return res

        max_val = max(nums)
        last_seen = [-1] * (max_val + 1)

        curr_sq_sum = 0
        total_ans = 0

        for r, x in enumerate(nums):
            p = last_seen[x]
            l = p + 1

            sub_sum = query(1, 0, n - 1, l, r)
            curr_sq_sum = (curr_sq_sum + 2 * sub_sum + (r - p)) % MOD
            update(1, 0, n - 1, l, r)

            total_ans = (total_ans + curr_sq_sum) % MOD
            last_seen[x] = r

        return total_ans