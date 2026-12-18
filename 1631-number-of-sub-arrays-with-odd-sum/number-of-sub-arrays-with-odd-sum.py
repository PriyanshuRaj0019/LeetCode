class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        MOD = 10**9 + 7
        even = 1  # Empty prefix sum (0) is even
        odd = 0
        parity = 0

        for x in arr:
            parity ^= x & 1
            if parity:
                odd += 1
            else:
                even += 1

        return (even * odd) % MOD