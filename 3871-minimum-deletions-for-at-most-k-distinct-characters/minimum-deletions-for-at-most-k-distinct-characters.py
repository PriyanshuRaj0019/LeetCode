class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f = sorted(Counter(s).values())
        if len(f) <= k:
            return 0
        return sum(f[: len(f)-k])
        