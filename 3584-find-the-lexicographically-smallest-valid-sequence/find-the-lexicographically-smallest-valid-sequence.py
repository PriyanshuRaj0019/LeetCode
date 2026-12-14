from typing import List


class Solution:
    def validSequence(self, word1: str, word2: str) -> List[int]:
        n, m = len(word1), len(word2)
        
        # last_pos[j] = largest starting index in word1 for an exact match of word2[j:]
        last_pos = [-1] * (m + 1)
        last_pos[m] = n
        
        j = m - 1
        for i in range(n - 1, -1, -1):
            if j >= 0 and word1[i] == word2[j]:
                last_pos[j] = i
                j -= 1

        ans: List[int] = []
        used_mismatch = False
        j = 0

        for i in range(n):
            if j == m:
                break
            if word1[i] == word2[j]:
                ans.append(i)
                j += 1
            elif not used_mismatch and last_pos[j + 1] > i:
                ans.append(i)
                used_mismatch = True
                j += 1

        return ans if len(ans) == m else []