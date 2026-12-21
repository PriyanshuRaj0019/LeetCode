from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        m, n = len(s1), len(s2)

        def get_lengths(s: str, idx: int) -> list[tuple[int, int]]:
            """Returns all (next_idx, parsed_value) for consecutive digits starting at idx."""
            res = []
            val = 0
            k = idx
            while k < len(s) and s[k].isdigit():
                val = val * 10 + int(s[k])
                res.append((k + 1, val))
                k += 1
            return res

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            # Both strings exhausted: valid only if offsets are completely aligned
            if i == m and j == n:
                return diff == 0

            # Branch on digits in s1 (adds wildcard lead to s1)
            if i < m and s1[i].isdigit():
                for nxt_i, val in get_lengths(s1, i):
                    if dfs(nxt_i, j, diff + val):
                        return True
                return False

            # Branch on digits in s2 (adds wildcard lead to s2)
            if j < n and s2[j].isdigit():
                for nxt_j, val in get_lengths(s2, j):
                    if dfs(i, nxt_j, diff - val):
                        return True
                return False

            # Both pointers are now at letters (or end of string)
            if diff == 0:
                if i < m and j < n and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)
                return False
            elif diff > 0:
                # Consume one character from s2 against s1's wildcard surplus
                if j < n:
                    return dfs(i, j + 1, diff - 1)
                return False
            else:
                # Consume one character from s1 against s2's wildcard surplus
                if i < m:
                    return dfs(i + 1, j, diff + 1)
                return False

        return dfs(0, 0, 0)