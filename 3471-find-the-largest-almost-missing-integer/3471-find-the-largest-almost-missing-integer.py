from collections import Counter
from typing import List


class Solution:
    def largestInteger(self, nums: List[int], k: int) -> int:
        n = len(nums)

        # Case 1: Only one subarray of size k (the whole array)
        if k == n:
            return max(nums)

        cnt = Counter(nums)

        # Case 2: Every element is its own subarray of size 1
        if k == 1:
            ans = -1
            for num, freq in cnt.items():
                if freq == 1 and num > ans:
                    ans = num
            return ans

        # Case 3: 1 < k < n -> only the first and last elements can be unique to 1 window
        ans = -1
        if cnt[nums[0]] == 1:
            ans = max(ans, nums[0])
        if cnt[nums[-1]] == 1:
            ans = max(ans, nums[-1])
        return ans