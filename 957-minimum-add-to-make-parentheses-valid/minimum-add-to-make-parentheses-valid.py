class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        open_unmatched = 0
        insertions = 0

        for ch in s:
            if ch == "(":
                open_unmatched += 1
            else:
                if open_unmatched > 0:
                    open_unmatched -= 1
                else:
                    insertions += 1

        return insertions + open_unmatched