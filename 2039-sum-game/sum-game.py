class Solution:
    def sumGame(self, num: str) -> bool:
        n = len(num)
        half = n // 2

        bal = 0
        q_left = 0
        q_right = 0

        for i, ch in enumerate(num):
            if i < half:
                if ch == "?":
                    q_left += 1
                else:
                    bal += int(ch)
            else:
                if ch == "?":
                    q_right += 1
                else:
                    bal -= int(ch)

        total_q = q_left + q_right
        if total_q % 2 == 1:
            return True

        # Using exact integer arithmetic: final_bal = bal + 9 * (q_left - q_right) / 2
        return 2 * bal + 9 * (q_left - q_right) != 0