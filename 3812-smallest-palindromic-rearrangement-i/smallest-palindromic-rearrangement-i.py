from collections import Counter


class Solution:
    def smallestPalindrome(self, s: str) -> str:
        freq = Counter(s)
        left_half: list[str] = []
        mid = ""

        for code in range(26):
            ch = chr(ord("a") + code)
            count = freq[ch]
            if count % 2 == 1:
                mid = ch
            left_half.append(ch * (count // 2))

        left = "".join(left_half)
        return left + mid + left[::-1]