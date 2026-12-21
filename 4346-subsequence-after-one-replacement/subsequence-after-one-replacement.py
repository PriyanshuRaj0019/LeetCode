class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        if m > n:
            return False

        # pref[i] = earliest index in t matching s[0..i], or -1 if impossible
        pref = [-1] * m
        j = 0
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j == n:
                break
            pref[i] = j
            j += 1

        # Case 1: already a subsequence with 0 replacements
        if pref[m - 1] != -1:
            return True

        # suff[i] = latest index in t matching s[i..m-1], or -1 if impossible
        suff = [-1] * m
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        # Case 2: replace exactly one character s[i] as a wildcard
        for i in range(m):
            if i > 0 and pref[i - 1] == -1:
                continue
            if i < m - 1 and suff[i + 1] == -1:
                continue

            left = pref[i - 1] if i > 0 else -1
            right = suff[i + 1] if i < m - 1 else n

            # Need at least one character strictly between left and right in t
            if left + 1 < right:
                return True

        return False