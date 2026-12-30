from typing import List


class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        def digit_sum(x: int) -> int:
            total = 0
            while x > 0:
                total += x % 10
                x //= 10
            return total

        n = len(nums)
        # Store (digit_sum, value, original_index) and sort to find the target permutation
        sorted_items = sorted((digit_sum(x), x, i) for i, x in enumerate(nums))
        perm = [idx for _, _, idx in sorted_items]

        visited = [False] * n
        swaps = 0

        for i in range(n):
            if visited[i] or perm[i] == i:
                continue

            cycle_len = 0
            curr = i
            while not visited[curr]:
                visited[curr] = True
                curr = perm[curr]
                cycle_len += 1

            swaps += cycle_len - 1

        return swaps