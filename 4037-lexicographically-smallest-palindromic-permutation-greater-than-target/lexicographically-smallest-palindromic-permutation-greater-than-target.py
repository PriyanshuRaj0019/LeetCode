from collections import Counter


class Solution:
    def lexPalindromicPermutation(self, s: str, target: str) -> str:
        n = len(s)
        cnt = Counter(s)

        # 1. Check if a palindromic permutation is possible
        mid = ""
        half_cnt = {}
        for ch in "abcdefghijklmnopqrstuvwxyz":
            freq = cnt[ch]
            if freq % 2 == 1:
                if mid:
                    return ""  # More than one odd-frequency character
                mid = ch
            if freq // 2 > 0:
                half_cnt[ch] = freq // 2

        m = n // 2
        # Edge case: n == 1
        if m == 0:
            return mid if mid > target else ""

        # 2. Try matching target[:m] greedily and record feasibility at each prefix
        rem = half_cnt.copy()
        max_match = 0
        while max_match < m:
            ch = target[max_match]
            if rem.get(ch, 0) > 0:
                rem[ch] -= 1
                max_match += 1
            else:
                break

        # Case 1: Full left half matches target[:m]
        if max_match == m:
            left = target[:m]
            cand = left + mid + left[::-1]
            if cand > target:
                return cand

        # Case 2: Diverge at the rightmost possible index i <= min(max_match, m - 1)
        # Restore counts step by step from right to left
        for i in range(min(max_match, m - 1), -1, -1):
            if i < max_match:
                rem[target[i]] += 1

            # Find the smallest available character strictly greater than target[i]
            for c_ord in range(ord(target[i]) + 1, ord("z") + 1):
                ch = chr(c_ord)
                if rem.get(ch, 0) > 0:
                    rem[ch] -= 1
                    # Build the smallest possible suffix from remaining counts
                    suffix = []
                    for s_ord in range(ord("a"), ord("z") + 1):
                        s_ch = chr(s_ord)
                        if rem.get(s_ch, 0) > 0:
                            suffix.append(s_ch * rem[s_ch])
                    left = target[:i] + ch + "".join(suffix)
                    return left + mid + left[::-1]

        return ""