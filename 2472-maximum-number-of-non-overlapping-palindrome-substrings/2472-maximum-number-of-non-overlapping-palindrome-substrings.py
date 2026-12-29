class Solution:

  def maxPalindromes(self, s: str, k: int) -> int:
    n = len(s)
    dp = [0] * (n + 1)

    for i in range(n):
      # Option 1: do not end a new palindrome at i
      if i > 0:
        dp[i + 1] = max(dp[i + 1], dp[i])

      # Option 2: odd-length palindromes centered at i
      l, r = i, i
      while l >= 0 and r < n and s[l] == s[r]:
        if r - l + 1 >= k:
          dp[r + 1] = max(dp[r + 1], dp[l] + 1)
          break
        l -= 1
        r += 1

      # Option 3: even-length palindromes centered between i and i + 1
      l, r = i, i + 1
      while l >= 0 and r < n and s[l] == s[r]:
        if r - l + 1 >= k:
          dp[r + 1] = max(dp[r + 1], dp[l] + 1)
          break
        l -= 1
        r += 1

    return dp[n]