from typing import List, Tuple


# Node tuple: (pref_char, pref_len, suff_char, suff_len, best, length)
Node = Tuple[str, int, str, int, int, int]


class Solution:
    def longestRepeating(
        self, s: str, queryCharacters: str, queryIndices: List[int]
    ) -> List[int]:
        n = len(s)
        tree: List[Node] = [("", 0, "", 0, 0, 0)] * (4 * n)

        def merge(a: Node, b: Node) -> Node:
            a_pc, a_pl, a_sc, a_sl, a_best, a_len = a
            b_pc, b_pl, b_sc, b_sl, b_best, b_len = b

            best = a_best if a_best >= b_best else b_best
            bridge = a_sl + b_pl if a_sc == b_pc else 0
            if bridge > best:
                best = bridge

            pref_char, pref_len = a_pc, a_pl
            if a_pl == a_len and a_sc == b_pc:
                pref_len += b_pl

            suff_char, suff_len = b_sc, b_sl
            if b_sl == b_len and a_sc == b_pc:
                suff_len += a_sl

            return (pref_char, pref_len, suff_char, suff_len, best, a_len + b_len)

        def build(idx: int, l: int, r: int) -> None:
            if l == r:
                ch = s[l]
                tree[idx] = (ch, 1, ch, 1, 1, 1)
                return
            mid = (l + r) // 2
            build(idx * 2, l, mid)
            build(idx * 2 + 1, mid + 1, r)
            tree[idx] = merge(tree[idx * 2], tree[idx * 2 + 1])

        def update(idx: int, l: int, r: int, pos: int, ch: str) -> None:
            if l == r:
                tree[idx] = (ch, 1, ch, 1, 1, 1)
                return
            mid = (l + r) // 2
            if pos <= mid:
                update(idx * 2, l, mid, pos, ch)
            else:
                update(idx * 2 + 1, mid + 1, r, pos, ch)
            tree[idx] = merge(tree[idx * 2], tree[idx * 2 + 1])

        build(1, 0, n - 1)
        ans: List[int] = []
        for ch, pos in zip(queryCharacters, queryIndices):
            update(1, 0, n - 1, pos, ch)
            ans.append(tree[1][4])
        return ans