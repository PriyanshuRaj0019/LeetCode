
class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        contribution = 0
        total = 0

        for i, char in enumerate(s):
            index = ord(char) - ord('a')

            contribution += i - last[index]
            total += contribution

            last[index] = i

        return total
