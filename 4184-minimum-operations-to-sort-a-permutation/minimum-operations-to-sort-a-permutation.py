from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 1:
            return 0

        pos0 = nums.index(0)

        forward = all(nums[(pos0 + i) % n] == i for i in range(n))
        backward = all(nums[(pos0 - i) % n] == i for i in range(n))

        if not forward and not backward:
            return -1

        ans = float("inf")

        if forward:
            if pos0 == 0:
                return 0
            ans = min(ans, pos0, n - pos0 + 2)

        if backward:
            rev_then_rot = n - pos0
            rot_then_rev = (pos0 + 1) % n + 1
            ans = min(ans, rev_then_rot, rot_then_rev)

        return ans