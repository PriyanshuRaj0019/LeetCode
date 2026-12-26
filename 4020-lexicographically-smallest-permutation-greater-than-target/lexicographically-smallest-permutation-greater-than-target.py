from collections import Counter


class Solution:
    def lexGreaterPermutation(self, s: str, target: str) -> str:
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1

        best_i = -1
        best_c = -1

        for i, ch in enumerate(target):
            t = ord(ch) - 97

            # Check if we can diverge at index i with a strictly larger character
            for c in range(t + 1, 26):
                if cnt[c] > 0:
                    best_i = i
                    best_c = c
                    break

            # Try to match target[i] to extend the prefix
            if cnt[t] > 0:
                cnt[t] -= 1
            else:
                break

        if best_i == -1:
            return ""

        # Reconstruct remaining character counts after prefix + best_c
        rem = Counter(s)
        for ch in target[:best_i]:
            rem[ch] -= 1
        diverge_ch = chr(best_c + 97)
        rem[diverge_ch] -= 1

        suffix = "".join(ch * rem[ch] for ch in sorted(rem))
        return target[:best_i] + diverge_ch + suffix