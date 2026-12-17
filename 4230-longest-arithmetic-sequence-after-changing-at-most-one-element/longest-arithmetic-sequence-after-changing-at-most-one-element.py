class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        left = [2] * n
        right = [2] * n
        left[0] = 1
        right[n - 1] = 1

        # Longest arithmetic subarray ending at each index i
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1

        # Longest arithmetic subarray starting at each index i
        for i in range(n - 3, -1, -1):
            if nums[i + 2] - nums[i + 1] == nums[i + 1] - nums[i]:
                right[i] = right[i + 1] + 1

        # Baseline: longest existing run or single-element extension at ends
        ans = max(max(left), max(right))
        if n >= 2:
            ans = max(ans, right[1] + 1, left[n - 2] + 1)

        # Evaluate replacing each interior element nums[i]
        for i in range(1, n - 1):
            # Extend just left or just right by 1
            ans = max(ans, left[i - 1] + 1, right[i + 1] + 1)

            span = nums[i + 1] - nums[i - 1]
            if span % 2 == 0:
                d = span // 2

                if i > 1 and (nums[i - 1] - nums[i - 2]) == d:
                    l_len = left[i - 1]
                else:
                    l_len = 1

                if i < n - 2 and (nums[i + 2] - nums[i + 1]) == d:
                    r_len = right[i + 1]
                else:
                    r_len = 1

                ans = max(ans, l_len + 1 + r_len)

        return ans