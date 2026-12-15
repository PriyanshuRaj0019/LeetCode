from typing import List


class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        for i, val in enumerate(nums):
            digit_sum = 0
            while val > 0:
                digit_sum += val % 10
                val //= 10

            if digit_sum == i:
                return i

        return -1