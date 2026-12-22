class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        left = 0
        ones = 0
        ans = ""

        for right, ch in enumerate(s):
            if ch == "1":
                ones += 1

            while left <= right and (ones > k or s[left] == "0"):
                if s[left] == "1":
                    ones -= 1
                left += 1

            if ones == k:
                sub = s[left : right + 1]
                if not ans or len(sub) < len(ans) or (len(sub) == len(ans) and sub < ans):
                    ans = sub

        return ans