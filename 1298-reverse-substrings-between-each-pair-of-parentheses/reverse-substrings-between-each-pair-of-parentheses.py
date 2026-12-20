class Solution:
    def reverseParentheses(self, s: str) -> str:
        n = len(s)
        pair = [0] * n
        stack = []

        # 1. Pair matching parentheses in O(n)
        for i, ch in enumerate(s):
            if ch == "(":
                stack.append(i)
            elif ch == ")":
                j = stack.pop()
                pair[i] = j
                pair[j] = i

        # 2. Traverse with direction flips at each bracket
        res = []
        i = 0
        direction = 1
        while i < n:
            ch = s[i]
            if ch == "(" or ch == ")":
                i = pair[i]
                direction = -direction
            else:
                res.append(ch)
            i += direction

        return "".join(res)