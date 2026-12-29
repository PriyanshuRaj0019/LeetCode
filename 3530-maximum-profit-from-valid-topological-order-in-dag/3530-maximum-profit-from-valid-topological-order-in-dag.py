from typing import List


class Solution:

  def maxProfit(
      self, n: int, edges: List[List[int]], score: List[int]
  ) -> int:
    # prereq[v] holds the bitmask of all nodes that must come before v
    prereq = [0] * n
    for u, v in edges:
      prereq[v] |= 1 << u

    total_states = 1 << n
    dp = [-1] * total_states
    dp[0] = 0

    for mask in range(total_states):
      curr_profit = dp[mask]
      if curr_profit == -1:
        continue

      # 1-based position for the next node to be processed
      pos = mask.bit_count() + 1

      # Try adding any valid node v not yet in mask
      for v in range(n):
        if (mask & (1 << v)) == 0 and (mask & prereq[v]) == prereq[v]:
          next_mask = mask | (1 << v)
          new_profit = curr_profit + score[v] * pos
          if new_profit > dp[next_mask]:
            dp[next_mask] = new_profit

    return dp[total_states - 1]