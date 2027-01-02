class Solution:
    def secondHighest(self, s: str) -> int:
        largest = -1
        second_largest = -1

        for ch in s:
            if ch.isdigit():
                digit = int(ch)
                if digit > largest:
                    second_largest = largest
                    largest = digit
                elif second_largest < digit < largest:
                    second_largest = digit

        return second_largest