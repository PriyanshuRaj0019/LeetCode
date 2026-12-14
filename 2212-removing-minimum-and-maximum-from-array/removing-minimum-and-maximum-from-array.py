from typing import List


class Solution:
    def minimumDeletions(self, nums: List[int]) -> int:
        n = len(nums)
        min_idx = 0
        max_idx = 0

        for i in range(1, n):
            if nums[i] < nums[min_idx]:
                min_idx = i
            elif nums[i] > nums[max_idx]:
                max_idx = i

        left = min(min_idx, max_idx)
        right = max(min_idx, max_idx)

        both_front = right + 1
        both_back = n - left
        split_ends = (left + 1) + (n - right)

        return min(both_front, both_back, split_ends)
        