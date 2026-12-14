class Solution:
    def maxActiveSectionsAfterTrade(self, s: str) -> int:
        base_ones = 0
        prev_zeros = 0
        curr_zeros = 0
        max_gain = 0

        for ch in s:
            if ch == "1":
                base_ones += 1
                if curr_zeros > 0:
                    if prev_zeros > 0:
                        max_gain = max(max_gain, prev_zeros + curr_zeros)
                    prev_zeros = curr_zeros
                    curr_zeros = 0
            else:
                curr_zeros += 1

        # Account for a trailing block of '0's at the end of s
        if curr_zeros > 0 and prev_zeros > 0:
            max_gain = max(max_gain, prev_zeros + curr_zeros)

        return base_ones + max_gain