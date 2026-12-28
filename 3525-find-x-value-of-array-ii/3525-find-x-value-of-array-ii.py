from typing import List


class Solution:
    def resultArray(self, nums: List[int], k: int, queries: List[List[int]]) -> List[int]:
        n = len(nums)
        size = 1
        while size < n:
            size <<= 1

        # Segment tree arrays:
        # prod[node] = product of segment elements mod k
        # cnt[node]  = list of length k, counts of prefix products mod k in segment
        prod = [1] * (2 * size)
        cnt = [[0] * k for _ in range(2 * size)]

        def make_leaf(val: int, node: int) -> None:
            r = val % k
            prod[node] = r
            c = [0] * k
            c[r] = 1
            cnt[node] = c

        def merge(l_prod: int, l_cnt: List[int], r_prod: int, r_cnt: List[int]):
            new_prod = (l_prod * r_prod) % k
            new_cnt = l_cnt[:]
            for r in range(k):
                if r_cnt[r]:
                    new_cnt[(l_prod * r) % k] += r_cnt[r]
            return new_prod, new_cnt

        # Build leaves
        for i, val in enumerate(nums):
            make_leaf(val, size + i)

        # Build internal nodes bottom-up
        for i in range(size - 1, 0, -1):
            lp, lc = prod[i << 1], cnt[i << 1]
            rp, rc = prod[i << 1 | 1], cnt[i << 1 | 1]
            prod[i], cnt[i] = merge(lp, lc, rp, rc)

        def update(idx: int, val: int) -> None:
            pos = size + idx
            make_leaf(val, pos)
            pos >>= 1
            while pos:
                lp, lc = prod[pos << 1], cnt[pos << 1]
                rp, rc = prod[pos << 1 | 1], cnt[pos << 1 | 1]
                prod[pos], cnt[pos] = merge(lp, lc, rp, rc)
                pos >>= 1

        def query(left: int, right: int, x: int) -> int:
            # Query inclusive range [left, right]
            l_res_p, l_res_c = 1, [0] * k
            r_res_p, r_res_c = 1, [0] * k

            l = size + left
            r = size + right
            while l <= r:
                if l & 1:
                    l_res_p, l_res_c = merge(l_res_p, l_res_c, prod[l], cnt[l])
                    l += 1
                if not (r & 1):
                    r_res_p, r_res_c = merge(prod[r], cnt[r], r_res_p, r_res_c)
                    r -= 1
                l >>= 1
                r >>= 1

            _, total_c = merge(l_res_p, l_res_c, r_res_p, r_res_c)
            return total_c[x]

        ans = []
        for idx, val, start, x in queries:
            update(idx, val)
            ans.append(query(start, n - 1, x))
        return ans
        