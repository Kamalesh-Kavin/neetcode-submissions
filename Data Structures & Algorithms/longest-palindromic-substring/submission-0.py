class Solution:
    def longestPalindrome(self, s: str) -> str:
        start, best = 0, 1

        def expand(l: int, r: int) -> None:
            nonlocal start, best
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            # after the loop, palindrome is s[l+1 : r], length r - l - 1
            if r - l - 1 > best:
                best = r - l - 1
                start = l + 1

        for i in range(len(s)):
            expand(i, i)       # odd-length, centered at i
            expand(i, i + 1)   # even-length, centered between i and i+1

        return s[start:start + best]