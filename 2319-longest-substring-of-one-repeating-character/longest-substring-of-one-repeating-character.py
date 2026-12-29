from typing import List


class Solution:

  def longestRepeating(
      self, s: str, queryCharacters: str, queryIndices: List[int]
  ) -> List[int]:
    n = len(s)
    size = 1
    while size < n:
      size <<= 1

    # Segment node fields: [pref_ch, pref_len, suff_ch, suff_len, best, length]
    pref_ch = [0] * (2 * size)
    pref_len = [0] * (2 * size)
    suff_ch = [0] * (2 * size)
    suff_len = [0] * (2 * size)
    best = [0] * (2 * size)
    seg_len = [0] * (2 * size)

    def pull(node: int) -> None:
      l, r = node << 1, (node << 1) | 1
      seg_len[node] = seg_len[l] + seg_len[r]

      pref_ch[node] = pref_ch[l]
      pref_len[node] = pref_len[l]
      suff_ch[node] = suff_ch[r]
      suff_len[node] = suff_len[r]

      cur_best = best[l] if best[l] >= best[r] else best[r]
      if suff_ch[l] == pref_ch[r]:
        bridge = suff_len[l] + pref_len[r]
        if bridge > cur_best:
          cur_best = bridge
        if pref_len[l] == seg_len[l]:
          pref_len[node] = seg_len[l] + pref_len[r]
        if suff_len[r] == seg_len[r]:
          suff_len[node] = seg_len[r] + suff_len[l]
      best[node] = cur_best

    chars = [ord(c) - 97 for c in s]
    for i, ch in enumerate(chars):
      idx = size + i
      pref_ch[idx] = suff_ch[idx] = ch
      pref_len[idx] = suff_len[idx] = best[idx] = seg_len[idx] = 1

    for i in range(n, size):
      idx = size + i
      pref_ch[idx] = suff_ch[idx] = -1
      seg_len[idx] = 1

    for node in range(size - 1, 0, -1):
      pull(node)

    ans = []
    for idx_q, ch_q in zip(queryIndices, queryCharacters):
      val = ord(ch_q) - 97
      pos = size + idx_q
      pref_ch[pos] = suff_ch[pos] = val
      pref_len[pos] = suff_len[pos] = best[pos] = 1

      pos >>= 1
      while pos:
        pull(pos)
        pos >>= 1

      ans.append(best[1])

    return ans