
from collections import Counter
from math import factorial

class Solution:
    def smallestPalindrome(self, s: str, k: int) -> str:
        freq = Counter(s)

        half = []
        mid = ""

        for ch in sorted(freq):
            if freq[ch] % 2:
                mid = ch

            half.append((ch, freq[ch] // 2))

        # Frequency of characters in the first half
        counts = dict(half)
        n = sum(counts.values())

        # Calculate total distinct permutations
        total = factorial(n)

        for count in counts.values():
            total //= factorial(count)

        if k > total:
            return ""

        # Construct the k-th lexicographical permutation
        left = []

        while n > 0:
            for ch in sorted(counts):
                if counts[ch] == 0:
                    continue

                # Number of permutations starting with ch
                ways = total * counts[ch] // n

                if k > ways:
                    k -= ways
                else:
                    left.append(ch)
                    counts[ch] -= 1
                    total = ways
                    n -= 1
                    break

        first_half = "".join(left)

        return first_half + mid + first_half[::-1]
