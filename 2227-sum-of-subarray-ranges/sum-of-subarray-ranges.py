from typing import List


class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        def sum_subarray_mins() -> int:
            total = 0
            stack = []  # indices with monotonically increasing values
            for i in range(n + 1):
                # Flush remaining elements when i == n
                while stack and (i == n or nums[stack[-1]] >= nums[i]):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    # (mid - left) choices for start, (i - mid) choices for end
                    total += nums[mid] * (mid - left) * (i - mid)
                stack.append(i)
            return total

        def sum_subarray_maxs() -> int:
            total = 0
            stack = []  # indices with monotonically decreasing values
            for i in range(n + 1):
                while stack and (i == n or nums[stack[-1]] <= nums[i]):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += nums[mid] * (mid - left) * (i - mid)
                stack.append(i)
            return total

        return sum_subarray_maxs() - sum_subarray_mins()