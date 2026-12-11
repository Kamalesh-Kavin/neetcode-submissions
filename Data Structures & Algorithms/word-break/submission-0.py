from typing import List

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words = set(wordDict)
        lengths = {len(w) for w in words}   # only try lengths that exist in the dict
        n = len(s)

        dp = [False] * (n + 1)
        dp[0] = True                         # empty prefix is segmentable

        for i in range(1, n + 1):
            for L in lengths:
                if L <= i and dp[i - L] and s[i - L:i] in words:
                    dp[i] = True
                    break
        return dp[n]