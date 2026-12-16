
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        # Longest non-decreasing subarray ending at i
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Longest non-decreasing subarray starting at i
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        # Try replacing each element
        for i in range(n):
            l = left[i - 1] if i > 0 else 0
            r = right[i + 1] if i < n - 1 else 0

            if l == 0 or r == 0:
                ans = max(ans, l + r + 1)
            elif i > 0 and i < n - 1:
                # Can connect both sides if a valid replacement exists
                if nums[i - 1] <= nums[i + 1]:
                    ans = max(ans, l + r + 1)
                else:
                    ans = max(ans, l + 1, r + 1)
            else:
                ans = max(ans, l + r + 1)

        return min(ans, n)
